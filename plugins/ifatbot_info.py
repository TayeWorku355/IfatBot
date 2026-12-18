# IfatBot info commands: .talive .menu .thelp

from . import ultroid_cmd
from .ifatbot_state import load_state, menu_text, uptime_text, HELP


@ultroid_cmd(pattern="talive$")
async def tb_alive(event):
    st = load_state()
    v = st["vars"]
    await event.eor(
        f"IfatBot\n"
        f"Owner: {v['owner']}\n"
        f"Bio: {v['owner_bio']}\n"
        f"Status: {'ON' if st['enabled'] else 'OFF'}  "
        f"BadIfat: {'ON' if st['badifat'] else 'OFF'}\n"
        f"Uptime: {uptime_text()}\n"
        f"{v.get('alive_extra', '')}"
    )


@ultroid_cmd(pattern=r"menu(?:\s+(\w+))?$")
async def tb_menu(event):
    st = load_state()
    sec = event.pattern_match.group(1)
    await event.eor(menu_text(st, sec))


@ultroid_cmd(pattern=r"thelp(?:\s+(\w+))?$")
async def tb_help(event):
    cmd = event.pattern_match.group(1)
    if not cmd:
        lines = ["IfatBot commands:"]
        for k in HELP:
            lines.append(f"- .{k}")
        lines.append("Details: .thelp <command>")
        await event.eor("\n".join(lines))
        return
    cmd = cmd.lower().lstrip(".")
    desc = HELP.get(cmd)
    if desc:
        await event.eor(f".{cmd} - {desc}")
    else:
        await event.eor(f"No command named {cmd}. Use .thelp")
