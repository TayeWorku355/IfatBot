![IfatBot banner](ifatbot_banner.png)

# IfatBot

IfatBot is a Telegram userbot built on the Ultroid codebase (Telethon),
with its own plugin pack in `plugins/` — menus, profile tools, admin
(BadIfat) commands, approval/redirect flow and fun commands.

The owner of IfatBot is Taye.

Made with Taye.

## Files added by IfatBot

- plugins/ifatbot_state.py     — shared state and menu text
- plugins/ifatbot_info.py      — .talive, .menu, .thelp
- plugins/ifatbot_switch.py    — .on, .off, .badtaye, .setvar, .vars
- plugins/ifatbot_admin.py     — .sewoch, .muteall, .unmuteall, .melsulgn
- plugins/ifatbot_profile.py   — .setpro, .setpfp, .schedpro, .setsto
- plugins/ifatbot_approve.py   — approve + redirect, .approved, .settgroup
- plugins/ifatbot_fun.py
- plugins/ifatbot_extras.py    — .addtr, .deltr, .listtr, .groupmode
- plugins/ifatbot_autobot.py   — .newbot (BotFather helper)
- plugins/ifatbot_web.py       — health page on $PORT (keeps Render awake with a pinger)

## IfatBot commands

| Command | What it does |
| --- | --- |
| .talive | IfatBot status card (uptime, on/off, BadIfat) |
| .menu | main menu; also .menu profile / admin / switch / info / approve |
| .thelp <cmd> | details for one command |
| .on / .off | turn IfatBot on or off |
| .badtaye on\|off | arm/disarm the dangerous commands |
| .sewoch | silently ban non-admin members (BadIfat ON, group admin only) |
| .muteall / .unmuteall | mute or unmute all non-admins |
| .melsulgn [all\|photo\|video\|file\|text] [n] | delete recent messages |
| .setpro bio\|name\|username <value> | change your Telegram profile |
| .setpfp | reply to a photo to change your profile photo |
| .schedpro HH:MM <bio> | change bio at a scheduled time |
| .setsto <text> | set a story (saves to Saved Messages fallback) |
| .settgroup <group> | set the group that approved private messages are copied to |
| .approved | list approved users |
| .setvar <key> <value> / .vars | customize the bot name, owner, bio text |
| .ta / .ta taye | the T art with the letter t |
| .ifat | owner card |
| .coin / .dice / .roll / .love / .gm / .q | fun commands |
| .addtr <trigger> \| <reply> | add an auto-reply (works in groups) |
| .deltr <trigger> / .listtr | remove / list auto-replies |
| .groupmode on\|off | turn group auto-replies on/off |
| .newbot <name> <username_bot> | ask BotFather to create a new bot and return its token |
| .newgroup <title> [@bot] | create a Telegram group (optionally adding a bot) |
| .newtgroup [title] | create a private group and set it as the forward target |

Note: `.alive` and `.help` belong to Ultroid itself, so IfatBot's are named
`.talive` and `.thelp`.

## Setup

1. Unzip this folder (`IfatBot/`).
2. Install Python 3.10 or newer.
3. Get `API_ID` and `API_HASH` from my.telegram.org → API development tools.
4. Open a terminal in this folder and run:

       pip install -r requirements.txt

5. Create the `.env` file:

       cp .env.sample .env        (Windows: copy .env.sample .env)

6. Get a session string:

       bash sessiongen

   Enter the phone number and the Telegram code, then copy the long string.
7. Edit `.env` and fill in:

       API_ID=your_id
       API_HASH=your_hash
       SESSION=your_session_string

8. Start the bot:

       python3 -m pyUltroid
       (or: bash startup)

9. In Telegram, send `.talive` or `.menu`.

## Deploying free (Render + cron-job.org)

1. Push the repo to GitHub (private is safest). Do NOT commit `.env`.
2. Render → New → Web Service → connect the repo:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python3 -m pyUltroid`
   - Environment Variables: `API_ID`, `API_HASH`, `SESSION`
   - `PORT` is set by Render automatically.
3. Deploy and copy the service URL.
4. cron-job.org → Create cronjob → paste the URL → Every 5 minutes → Enable.
   This keeps the free Render service awake.

## Security

- Never share `.env`, `API_HASH` or `SESSION` — the session string is a full
  login to your Telegram account.
- `.env` is listed in `.gitignore`; keep it that way.


## BotFather (optional: the bot's own profile and description)

Username: use something ending in `bot`, e.g. `username_ifatbot`
(or `IfatBot_bot` if the name is free).

In @BotFather:
- /newbot → name: IfatBot → username: username_ifatbot
- /setdescription → paste the text in IFATBOT_DESCRIPTION.txt
- /setabouttext → short line: IfatBot — Telegram userbot, made with Taye
- /setuserpic → send ifatbot_banner.png
- /setinline → enable inline (pick a placeholder)

The full command description is in IFATBOT_DESCRIPTION.txt.
