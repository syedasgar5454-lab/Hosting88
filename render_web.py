import asyncio
import importlib.util
import os
from aiohttp import web

BOT_FILE = "CustomSMSBot12 (26).py"


def load_bot_module():
    spec = importlib.util.spec_from_file_location("sms_bot_mod", BOT_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


async def start_health_server():
    app = web.Application()

    async def health(_request):
        return web.Response(text="OK")

    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", "10000"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    return runner


async def main():
    runner = await start_health_server()
    mod = load_bot_module()

    # Env override (recommended)
    env_token = os.getenv("BOT_TOKEN")
    if env_token:
        mod.BOT_TOKEN = env_token

    try:
        await mod.main()
    finally:
        await runner.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
