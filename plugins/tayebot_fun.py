# TayeBot fun/unique commands

import random

from . import ultroid_cmd

T_ART = (
    "      t\n"
    "      t\n"
    "t t t t t t\n"
    "      t\n"
    "      t\n"
    "      t t t t"
)


@ultroid_cmd(pattern=r"ta(?:\s+([\s\S]*))?$")
async def tb_ta(event):
    arg = (event.pattern_match.group(1) or "").strip()
    if not arg:
        await event.eor(T_ART)
        return
    if arg.lower() == "taye":
        spaced = " ".join(list("taye"))
        await event.eor(spaced + "\n\n" + T_ART)
        return
    spaced = " ".join(list(arg))
    await event.eor(spaced + "\n\n" + T_ART)


@ultroid_cmd(pattern=r"taye$")
async def tb_taye(event):
    await event.eor("Taye Worku 👑 Ethiopia 🇪🇹")


@ultroid_cmd(pattern=r"coin$")
async def tb_coin(event):
    await event.eor(random.choice(["Heads", "Tails"]))


@ultroid_cmd(pattern=r"dice$")
async def tb_dice(event):
    await event.eor(str(random.randint(1, 6)))


@ultroid_cmd(pattern=r"love\s*([\s\S]*)$")
async def tb_love(event):
    name = (event.pattern_match.group(1) or "").strip() or "Taye"
    n = random.randint(50, 100)
    await event.eor(f"{name} ❤️ {n}%")


@ultroid_cmd(pattern=r"gm$")
async def tb_gm(event):
    await event.eor(random.choice([
        "እንደ ጠዋቱ ፀሐይ ደማቅ ቀን ይሁንልህ",
        "Good morning! ዛሬም ደስታ ይሙላ ልብህ",
        "ጠዋቱ ተነስተህ በል ጸሎት ያለው ቀን",
    ]))


@ultroid_cmd(pattern=r"q$")
async def tb_quote(event):
    await event.eor(random.choice([
        "“ጥሩ ተስፋ ያለው ሰው ጥሩ ነገር ያገኛል።”",
        "“ዛሬ የምትሰራው ነገዬህን ይገነባል።”",
        "“ደስታ በትንሽ ነገር ይጀምራል።”",
    ]))


@ultroid_cmd(pattern=r"roll$")
async def tb_roll(event):
    a, b = sorted([random.randint(1, 100), random.randint(1, 100)])
    await event.eor(f"🎯 {random.randint(a, b)}")
