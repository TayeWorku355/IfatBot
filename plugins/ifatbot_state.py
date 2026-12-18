# IfatBot shared state (Ultroid plugin helper)
import os
import json
import time

STATE_FILE = os.path.join(os.path.expanduser("~"), ".ifatbot_state.json")
START_TIME = time.time()

DEFAULT_STATE = {
    "enabled": True,
    "badifat": False,
    "approved": [],
    "target_group": None,
    "scheduled_profile": None,
    "group_active": True,
    "auto_replies": {},
    "vars": {
        "bot_name": "IfatBot",
        "owner": "Taye Worku",
        "owner_bio": "Taye Worku — Ethiopia",
        "alive_extra": "online",
    },
}

HELP = {
    "talive": "IfatBot status card",
    "menu": "All menus: .menu [profile|admin|switch|info|approve]",
    "thelp": "Command details: .thelp <command>",
    "on": "Turn IfatBot ON",
    "off": "Turn IfatBot OFF",
    "badifat": "Enable/disable dangerous commands: .badifat on|off",
    "sewoch": "Silently ban non-admin members in the group",
    "muteall": "Mute all non-admins in the group",
    "unmuteall": "Unmute all in the group",
    "melsulgn": "Delete recent messages: .melsulgn [all|photo|video|file|text] [n]",
    "setpro": "Change profile: .setpro bio|name|username <value>",
    "setpfp": "Reply to a photo with .setpfp to change profile photo",
    "schedpro": "Schedule bio change: .schedpro HH:MM <bio>",
    "setsto": "Set story text: .setsto <text>",
    "settgroup": "Set redirect group: .settgroup <group id or @username>",
    "approved": "List approved users",
    "setvar": "Customize: .setvar <key> <value>",
    "vars": "List custom variables",
}


def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            base = json.loads(json.dumps(DEFAULT_STATE))
            v = data.get("vars")
            if isinstance(v, dict):
                base["vars"].update(v)
            for k in ("enabled", "badifat", "approved", "target_group", "scheduled_profile", "group_active", "auto_replies"):
                if k in data:
                    base[k] = data[k]
            return base
        except Exception:
            pass
    return json.loads(json.dumps(DEFAULT_STATE))


def save_state(st):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=2)


def is_active(st=None):
    st = st or load_state()
    return bool(st.get("enabled", True))


def is_bad(st=None):
    st = st or load_state()
    return bool(st.get("badifat", False))


def uptime_text():
    sec = int(time.time() - START_TIME)
    h, r = divmod(sec, 3600)
    m, s = divmod(r, 60)
    return f"{h}h {m}m {s}s"


def menu_text(st, section=None):
    v = st["vars"]
    status = "ON" if st["enabled"] else "OFF"
    bad = "ON" if st["badifat"] else "OFF"
    head = (
        f"╔═══ {v['bot_name']} Menu ═══╗\n"
        f"║ {v['owner']}\n"
        f"║ Status: {status}   BadIfat: {bad}\n"
        f"╠══════════════════╣\n"
    )
    if section == "profile":
        body = ("║ PROFILE\n║ .setpro bio <text>\n║ .setpro name <first last>\n"
                "║ .setpro username <name>\n║ .setpfp (reply to photo)\n"
                "║ .schedpro HH:MM <bio>\n║ .setsto <text>\n")
    elif section == "admin":
        body = ("║ ADMIN (BadIfat)\n║ .badifat on|off\n║ .sewoch - silent ban\n"
                "║ .muteall / .unmuteall\n║ .melsulgn [type] [n]\n")
    elif section == "switch":
        body = "║ SWITCH\n║ .on / .off\n║ .badifat on|off\n"
    elif section == "info":
        body = ("║ INFO\n║ .talive\n║ .menu [profile|admin|switch|info]\n"
                "║ .thelp <command>\n║ .approved\n║ .vars / .setvar <key> <value>\n")
    elif section == "approve":
        body = "║ APPROVE\n║ .approved - list\n║ .settgroup <group> - redirect target\n"
    else:
        body = ("║ 1. SWITCH - .menu switch\n║ 2. PROFILE - .menu profile\n"
                "║ 3. ADMIN - .menu admin\n║ 4. INFO - .menu info\n"
                "║ 5. APPROVE - .menu approve\n║ 6. CUSTOMIZE - .setvar / .vars\n")
    return head + body + "╚══════════════════╝"
