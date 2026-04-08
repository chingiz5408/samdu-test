# bot/worker.py

import asyncio
import json
import redis
import os
import django
import sys

from aiogram import Bot, Dispatcher

# MUHIM: project rootni pathga qo‘shamiz
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

# Django setup
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tools.settings")
django.setup()

from bot.handlers import routers


BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Routerlarni ulash
for router in routers:
    print("router lar ulandi")
    dp.include_router(router)


# Redis
r = redis.Redis(
    host="redis",
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True
)


# =========================
# Redis worker
# =========================

async def redis_worker():

    print("Redis worker started...")

    while True:

        _, data = r.brpop("bot_queue")

        message = json.loads(data)

        try:

            if message.get("type") == "quiz":

                await bot.send_poll(
                    chat_id=message["chat_id"],
                    question=message["question"],
                    options=message["options"],
                    type="quiz",
                    correct_option_id=message["correct_option_id"],
                    is_anonymous=False
                )

            else:

                await bot.send_message(
                    chat_id=message["chat_id"],
                    text=message["text"]
                )

        except Exception as e:
            print("ERROR:", e)


# =========================
# MAIN
# =========================

async def main():

    print("Bot started...")

    await asyncio.gather(
        dp.start_polling(bot),
        redis_worker()
    )


if __name__ == "__main__":
    asyncio.run(main())