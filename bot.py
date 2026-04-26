import asyncio
import re
import os
from aiogram import Bot, Dispatcher, types
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime

TOKEN = os.getenv("BOT_TOKEN")
GROUP_ID = int(os.getenv("GROUP_ID"))

bot = Bot(token=TOKEN)
dp = Dispatcher()

reports = []
pattern = re.compile(r"^\d+\.\s?.+")

@dp.message()
async def collect_reports(message: types.Message):
    global reports
    
    if message.chat.id != GROUP_ID:
        return

    text = message.text.strip()

    if pattern.match(text):
        reports.append(text)

async def send_report():
    global reports
    
    if not reports:
        return

    formatted = "\n".join(reports[:15])
    now = datetime.now().strftime("%H:%M")
    text = f"Отчет за {now}\n\n{formatted}"

    await bot.send_message(GROUP_ID, text)
    reports = []

async def main():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(send_report, "cron", minute=0)
    scheduler.start()

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
