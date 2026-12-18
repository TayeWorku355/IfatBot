# IfatBot switches: .on .off .badifat .setvar .vars

from . import ultroid_cmd
from .ifatbot_state import load_state, save_state, is_active


@ultroid_cmd(pattern=r"on$")
async def tb_on(event):
    st = load_state()
    st["enabled"] = True
    save_state(st)
    await event.eor("IfatBot ON")


@ultroid_cmd(pattern=r"off$")
async def tb_off(event):
    st = load_state()
    st["enabled"] = False
    save_state(st)
    await event.eor("IfatBot OFF")


@ultroid_cmd(pattern=r"badifat\s+(on|off)$")
async def tb_badifat(event):
    if not is_active():
        return
    arg = event.pattern_match.group(1)
    st = load_state()
    st["badifat"] = arg == "on"
    save_state(st)
    await event.eor("BadIfat ON" if st["badifat"] else "BadIfat OFF")


@ultroid_cmd(pattern=r"setvar\s+(\w+)\s+([\s\S]+)$")
async def tb_setvar(event):
    if not is_active():
        return
    key = event.pattern_match.group(1)
    val = event.pattern_match.group(2).strip()
    st = load_state()
    st["vars"][key] = val
    save_state(st)
    await event.eor(f"{key} = {val}")


@ultroid_cmd(pattern=r"vars$")
async def tb_vars(event):
    st = load_state()
    lines = [f"{k}: {v}" for k, v in st["vars"].items()]
    await event.eor("\n".join(lines))
