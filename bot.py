import os
import asyncio
from aiohttp import web
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

async def health_check(request):
    return web.Response(text="OK - 24/7 alive")

async def start_web_server():
    app = web.Application()
    app.router.add_get("/health", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

@bot.event
async def on_ready():
    print(f"Bot aktivdir: {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Slash komandalar sinxronlaşdı: {len(synced)}")
    except Exception as e:
        print("Sync xətası:", e)

async def main():
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN tapılmadı! Environment Variables-a əlavə et.")
    await start_web_server()
    async with bot:
        await bot.start(TOKEN)

asyncio.run(main())

