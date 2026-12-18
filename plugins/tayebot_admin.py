# TayeBot admin (BadTaye) commands: .sewoch .muteall .unmuteall .melsulgn

from telethon.tl.types import ChatBannedRights
from telethon.tl.functions.channels import EditBannedRequest

from . import ultroid_cmd
from .tayebot_state import is_active, is_bad


@ultroid_cmd(pattern=r"sewoch$")
async def tb_sewoch(event):
    if not is_active() or not is_bad():
        return
    if not event.is_group:
        return
    me = await event.client.get_me()
    try:
        async for p in event.client.iter_participants(event.chat_id):
            if p.id == me.id or getattr(p, "bot", False):
                continue
            maj = getattr(p, "participant", None)
            if maj is not None and (getattr(maj, "admin_rights", None) is not None
                                    or getattr(maj, "creator", False)):
                continue
            try:
                await event.client(EditBannedRequest(
                    event.chat_id, p.id,
                    ChatBannedRights(until_date=None, view_messages=True)))
            except Exception:
                pass
    except Exception:
        pass
    await event.delete()


@ultroid_cmd(pattern=r"muteall$")
async def tb_muteall(event):
    if not is_active() or not is_bad():
        return
    if not event.is_group:
        return
    me = await event.client.get_me()
    rights = ChatBannedRights(until_date=None, send_messages=True, send_media=True,
                              send_stickers=True, send_gifs=True, send_links=True)
    try:
        async for p in event.client.iter_participants(event.chat_id):
            if p.id == me.id or getattr(p, "bot", False):
                continue
            maj = getattr(p, "participant", None)
            if maj is not None and (getattr(maj, "admin_rights", None) is not None
                                    or getattr(maj, "creator", False)):
                continue
            try:
                await event.client(EditBannedRequest(event.chat_id, p.id, rights))
            except Exception:
                pass
    except Exception:
        pass
    await event.eor("Muted all")


@ultroid_cmd(pattern=r"unmuteall$")
async def tb_unmuteall(event):
    if not is_active() or not is_bad():
        return
    if not event.is_group:
        return
    rights = ChatBannedRights(until_date=None)
    me = await event.client.get_me()
    try:
        async for p in event.client.iter_participants(event.chat_id):
            if p.id == me.id or getattr(p, "bot", False):
                continue
            try:
                await event.client(EditBannedRequest(event.chat_id, p.id, rights))
            except Exception:
                pass
    except Exception:
        pass
    await event.eor("Unmuted all")


@ultroid_cmd(pattern=r"melsulgn(?:\s+(\w+))?(?:\s+(\d+))?$")
async def tb_melsulgn(event):
    if not is_active() or not is_bad():
        return
    kind = (event.pattern_match.group(1) or "all").lower()
    limit = int(event.pattern_match.group(2) or 20)
    ids = []
    try:
        async for msg in event.client.iter_messages(event.chat_id, limit=limit):
            if msg.out:
                ids.append(msg.id)
                continue
            if kind == "all":
                ids.append(msg.id)
            elif kind == "photo" and msg.photo:
                ids.append(msg.id)
            elif kind == "video" and msg.video:
                ids.append(msg.id)
            elif kind == "file" and msg.document:
                ids.append(msg.id)
            elif kind == "text" and msg.text:
                ids.append(msg.id)
    except Exception:
        pass
    if ids:
        try:
            await event.client.delete_messages(event.chat_id, ids)
        except Exception:
            pass
    await event.delete()
