# TayeBot keep-alive web server for free hosts (Render etc.)
# Opens an HTTP health page on $PORT so an uptime pinger can keep it awake.

import os
import asyncio

_started = False


async def _start_web():
    from aiohttp import web

    port = int(os.environ.get("PORT", "8080"))

    async def health(request):
        return web.Response(text="TayeBot alive")

    app = web.Application()
    app.router.add_get("/", health)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()


def _ensure_started():
    global _started
    if _started:
        return
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            loop.create_task(_start_web())
            _started = True
    except Exception:
        pass


_ensure_started()
