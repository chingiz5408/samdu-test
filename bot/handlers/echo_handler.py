# bot/handlers/start_handler.py

from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text == "salom")
async def start_handler(message: Message):

    
    await message.answer(
        "Assalomu alaykum! Siz bazaga saqlandingiz."
    )