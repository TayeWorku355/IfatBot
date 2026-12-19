
# IfatBot HTTP health server for Render

import os
import threading
from aiohttp import web


async def health(request):
    return web.Response(
        text="IfatBot is alive!",
        status=200
    )


def run_web_server():
    app = web.Application()
    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    port = int(os.environ.get("PORT", "10000"))

    web.run_app(
        app,
        host="0.0.0.0",
        port=port,
        handle_signals=False,
        print=None
    )


threading.Thread(
    target=run_web_server,
    daemon=True,
    name="IfatBot-WebServer"
).start()
