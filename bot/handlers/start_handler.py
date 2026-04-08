# bot/handlers/start_handler.py

from aiogram import Router, F
from aiogram.types import Message

from accaunt.models import TelegramUser


router = Router()


@router.message(F.text == "/start")
async def start_handler(message: Message):
    print("foydalanuvchi start bosdi")
    user = message.from_user

    TelegramUser.objects.get_or_create(
        telegram_id=user.id,
        defaults={
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
        }
    )

    await message.answer(
        "Assalomu alaykum! Siz bazaga saqlandingiz."
    )