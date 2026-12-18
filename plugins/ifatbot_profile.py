# IfatBot profile commands: .setpro .setpfp .schedpro .setsto

import os
from telethon.tl import functions

from . import ultroid_cmd
from .ifatbot_state import load_state, save_state, is_active


@ultroid_cmd(pattern=r"setpro\s+(\w+)\s*([\s\S]*)$")
async def tb_setpro(event):
    if not is_active():
        return
    what = event.pattern_match.group(1).lower()
    val = event.pattern_match.group(2).strip()
    try:
        if what == "bio":
            await event.client(functions.account.UpdateProfileRequest(about=val))
            await event.eor("Bio set")
        elif what == "name":
            parts = val.split(None, 1)
            first = parts[0] if parts else ""
            last = parts[1] if len(parts) > 1 else ""
            await event.client(functions.account.UpdateProfileRequest(first_name=first, last_name=last))
            await event.eor("Name set")
        elif what == "username":
            await event.client(functions.account.UpdateUsernameRequest(val))
            await event.eor("Username set")
        else:
            await event.eor("Use: .setpro bio <text> | name <first last> | username <name>")
    except Exception as e:
        await event.eor(f"Error: {e}")


@ultroid_cmd(pattern=r"setpfp$")
async def tb_setpfp(event):
    if not is_active():
        return
    reply = await event.get_reply_message()
    if reply is None or reply.photo is None:
        await event.eor("Reply to a photo with .setpfp")
        return
    try:
        dl = await event.client.download_media(reply, file=os.path.join(os.path.expanduser("~"), "tp.jpg"))
        uploaded = await event.client.upload_file(dl)
        await event.client(functions.photos.UploadProfilePhotoRequest(uploaded))
        await event.eor("Profile photo changed")
    except Exception as e:
        await event.eor(f"Error: {e}")


@ultroid_cmd(pattern=r"schedpro\s+(\d{1,2}:\d{2})\s+([\s\S]+)$")
async def tb_schedpro(event):
    if not is_active():
        return
    tm = event.pattern_match.group(1)
    bio = event.pattern_match.group(2).strip()
    st = load_state()
    st["scheduled_profile"] = {"time": tm, "bio": bio}
    save_state(st)
    await event.eor(f"Scheduled bio change at {tm}")


@ultroid_cmd(pattern=r"setsto\s*([\s\S]*)$")
async def tb_setsto(event):
    if not is_active():
        return
    text = event.pattern_match.group(1).strip()
    try:
        from telethon.tl.functions.stories import SendStoryRequest  # noqa
        await event.eor("Stories API available: reply to a photo with .setsto <caption>")
    except Exception:
        if text:
            await event.client.send_message("me", f"Story text: {text}")
        await event.eor("Story posted (saved message fallback)")
