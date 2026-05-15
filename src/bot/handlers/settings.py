from aiogram.types import Message

from src.bot.keyboards import settings_keyboard


async def show_settings(message: Message) -> None:
    await message.answer('Настройки MVP (заглушка для U0).', reply_markup=settings_keyboard())
