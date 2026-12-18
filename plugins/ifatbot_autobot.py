# IfatBot: quick BotFather helper — create a new bot from inside Telegram
# Usage: .newbot <display name> <username_bot>

import asyncio
import re

from . import ultroid_cmd
from .ifatbot_state import load_state, save_state


async def _last_text(client, entity, tries=6):
    for _ in range(tries):
        await asyncio.sleep(1.5)
        last = None
        async for m in client.iter_messages(entity, limit=1):
            last = m.text or ""
        if last:
            return last
    return ""


@ultroid_cmd(pattern=r"newbot\s+([\s\S]+?)\s+(\S+)$")
async def tb_newbot(event):
    name = event.pattern_match.group(1).strip()
    username = event.pattern_match.group(2).strip().lstrip("@")
    if not username.lower().endswith("bot"):
        await event.eor("Username must end with 'bot' (for example IfatBot_bot)")
        return
    try:
        bf = await event.client.get_entity("BotFather")
    except Exception as e:
        await event.eor(f"BotFather not found: {e}")
        return
    try:
        await event.eor("Creating bot with BotFather...")
        await event.client.send_message(bf, "/newbot")
        await _last_text(event.client, bf)
        await event.client.send_message(bf, name)
        await _last_text(event.client, bf)
        await event.client.send_message(bf, username)
        txt = await _last_text(event.client, bf)
        token = None
        m = re.search(r"\b(\d+:[\w\-]{20,})\b", txt or "")
        if m:
            token = m.group(1)
        if token:
            await event.eor(f"Bot created.\nToken: {token}\n\nKeep it secret.")
        else:
            await event.eor(f"BotFather reply: {(txt or '')[:800]}")
    except Exception as e:
        await event.eor(f"Error: {e}")


@ultroid_cmd(pattern=r"newgroup\s+([^\n]+?)(?:\s+@?(\w+))?$")
async def tb_newgroup(event):
    title = event.pattern_match.group(1).strip()
    botname = event.pattern_match.group(2)
    users = []
    try:
        if botname:
            ent = await event.client.get_entity(botname)
            users.append(ent)
        from telethon.tl.functions.messages import CreateChatRequest
        res = await event.client(CreateChatRequest(users=users, title=title))
        chat = res.chats[0] if getattr(res, "chats", None) else None
        if chat:
            await event.eor(f"Group created: {title} (id: {chat.id})")
        else:
            await event.eor("Group created")
    except Exception as e:
        await event.eor(f"Error: {e}")


@ultroid_cmd(pattern=r"newtgroup(?:\s+(.+))?$")
async def tb_newtgroup(event):
    title = (event.pattern_match.group(1) or "IfatBot Private").strip()
    try:
        from telethon.tl.functions.messages import CreateChatRequest
        res = await event.client(CreateChatRequest(users=[], title=title))
        chat = res.chats[0] if getattr(res, "chats", None) else None
        if not chat:
            await event.eor("Group created but no id returned")
            return
        st = load_state()
        st["target_group"] = chat.id
        save_state(st)
        await event.eor(f"Private group created and set as forward target: {title} (id {chat.id})")
    except Exception as e:
        await event.eor(f"Error: {e}")
