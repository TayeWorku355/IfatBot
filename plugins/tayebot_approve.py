# TayeBot approve/redirect flow + scheduled bio runner (incoming handlers)

import datetime
from telethon import events
from telethon.tl import functions

from . import ultroid_bot
from .tayebot_state import load_state, save_state


async def tb_incoming_event(event):
    st = load_state()
    if not st.get("enabled", True):
        return
    if not event.is_private:
        return
    try:
        sender = await event.get_sender()
        uid = sender.id
        text = (event.raw_text or "").strip()
        approved = st.get("approved", [])
        if uid not in approved:
            if "taye" in text.lower():
                approved.append(uid)
                st["approved"] = approved
                save_state(st)
                await event.reply("Approved")
            return
        tg = st.get("target_group")
        if tg and text:
            try:
                await event.client.send_message(tg, f"From {sender.first_name}: {text}")
            except Exception:
                pass
    except Exception:
        pass


async def tb_schedule_runner(event):
    st = load_state()
    sched = st.get("scheduled_profile")
    if not sched:
        return
    now = datetime.datetime.now().strftime("%H:%M")
    if now == sched.get("time"):
        try:
            await event.client(functions.account.UpdateProfileRequest(about=sched.get("bio", "")))
            st["scheduled_profile"] = None
            save_state(st)
        except Exception:
            pass


ultroid_bot.add_handler(tb_incoming_event, events.NewMessage(incoming=True, func=lambda e: e.is_private))
ultroid_bot.add_handler(tb_schedule_runner, events.NewMessage(incoming=True))

from . import ultroid_cmd  # noqa: E402


@ultroid_cmd(pattern=r"approved$")
async def tb_approved(event):
    st = load_state()
    names = ", ".join(map(str, st.get("approved", [])))
    await event.eor("Approved: " + (names or "none"))


@ultroid_cmd(pattern=r"settgroup(?:\s+(.+))?$")
async def tb_settgroup(event):
    st = load_state()
    arg = event.pattern_match.group(1)
    if not arg:
        await event.eor(f"Target group: {st.get('target_group')}")
        return
    try:
        ent = await event.client.get_entity(arg.strip())
        st["target_group"] = ent.id
        save_state(st)
        await event.eor(f"Target group set: {ent.id}")
    except Exception as e:
        await event.eor(f"Error: {e}")
