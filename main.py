from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from random import choice
import asyncio
import os
from aiohttp import web
from dotenv import load_dotenv

PORT = int(os.getenv("PORT", "8000"))

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

VIDEOS = []
with open("videos.txt", "r", encoding="utf-8") as f:
    for i in f.readlines():
        VIDEOS.append(i.rstrip())
        
def main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="кереветка, рамсрпямбляйся")]],
        resize_keyboard=True
    )

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Мы готовимся к выпрямлению.\nНажми «кереветка, рамсрпямбляйся», чтобы получить случайное видео.", reply_markup=main_keyboard())

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("🦐 Помогите!\n\n/start — включить клавиатуру\n/help — помощь\n/exit — убрать клавиатуру\n\nОтправь «1», чтобы получить видео.")

@dp.message(Command("exit"))
async def cmd_exit(message: Message):
    await message.answer("Клавиатура убрана. До встречи!", reply_markup=ReplyKeyboardRemove())

@dp.message(F.text == "кереветка, рамсрпямбляйся")
async def send_random_video(message: Message):
    if not VIDEOS:
        await message.answer("Кажется, криветке нечего смотреть — файл videos.txt пуст 🦐")
        return
    await message.answer(choice(VIDEOS), disable_web_page_preview=False)
# --- Simple aiohttp web app (fake HTTP server / healthcheck) ---
async def handle_root(request):
    return web.Response(text="OK")

async def create_web_app():
    app = web.Application()
    app.add_routes([web.get("/", handle_root)])
    async def handle_health(request):
        return web.Response(text="alive")
    app.add_routes([web.get("/health", handle_health)])
    return app

async def main():
    # aiohttp server
    app = await create_web_app()
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", int(os.getenv("PORT", "8000")))
    await site.start()
    print("Fake web server running...")

    # Telegram bot polling
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot stopped.")
