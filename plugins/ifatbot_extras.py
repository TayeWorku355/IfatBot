# IfatBot extras: custom auto-replies in groups, group mode toggle

from telethon import events

from . import ultroid_cmd, ultroid_bot
from .ifatbot_state import load_state, save_state


async def ifat_auto_reply(event):
    st = load_state()
    if not st.get("enabled", True):
        return
    if not st.get("group_active", True):
        return
    if event.out:
        return
    text = (event.raw_text or "").lower()
    if not text:
        return
    replies = st.get("auto_replies") or {}
    for key, val in replies.items():
        if key.lower() in text:
            try:
                await event.reply(val)
            except Exception:
                pass
            return


ultroid_bot.add_handler(
    ifat_auto_reply,
    events.NewMessage(incoming=True, func=lambda e: e.is_group or e.is_private),
)


@ultroid_cmd(pattern=r"addtr\s+([^|]+)\|([\s\S]+)$")
async def tb_addtr(event):
    key = event.pattern_match.group(1).strip()
    val = event.pattern_match.group(2).strip()
    st = load_state()
    st.setdefault("auto_replies", {})[key] = val
    save_state(st)
    await event.eor(f"Auto-reply added: {key} → {val}")


@ultroid_cmd(pattern=r"deltr\s+([\s\S]+)$")
async def tb_deltr(event):
    key = event.pattern_match.group(1).strip()
    st = load_state()
    ar = st.get("auto_replies") or {}
    if key in ar:
        del ar[key]
        st["auto_replies"] = ar
        save_state(st)
        await event.eor(f"Removed: {key}")
    else:
        await event.eor("Not found")


@ultroid_cmd(pattern=r"listtr$")
async def tb_listtr(event):
    st = load_state()
    ar = st.get("auto_replies") or {}
    if not ar:
        await event.eor("No auto-replies set")
        return
    lines = [f"{k} → {v}" for k, v in ar.items()]
    await event.eor("\n".join(lines))


@ultroid_cmd(pattern=r"groupmode\s+(on|off)$")
async def tb_groupmode(event):
    arg = event.pattern_match.group(1)
    st = load_state()
    st["group_active"] = arg == "on"
    save_state(st)
    await event.eor("Group auto-reply ON" if st["group_active"] else "Group auto-reply OFF")
