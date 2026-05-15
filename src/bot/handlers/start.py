from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.bot.commands import set_bot_commands
from src.bot.handlers.history import delete_history_placeholder
from src.bot.handlers.menu import show_main_menu
from src.bot.handlers.settings import show_settings

router = Router()


@router.startup()
async def on_startup(*args, **kwargs) -> None:
    bot = kwargs.get('bot')
    if bot:
        await set_bot_commands(bot)


@router.message(Command('start'))
@router.message(Command('menu'))
async def menu_command(message: Message) -> None:
    await show_main_menu(message)


@router.message(Command('help'))
async def help_command(message: Message) -> None:
    await message.answer('Я учебный помощник. Отправь задание текстом, фото или голосом.', reply_markup=None)


@router.message(Command('new'))
async def new_command(message: Message) -> None:
    await message.answer('Начинаем новый сценарий. Пришли задание.')


@router.message(Command('settings'))
async def settings_command(message: Message) -> None:
    await show_settings(message)


@router.message(Command('delete_history'))
async def delete_history_command(message: Message) -> None:
    await delete_history_placeholder(message)


@router.message(Command('back'))
async def back_command(message: Message) -> None:
    await message.answer('Назад сейчас недоступен в U0. Используй меню или начни новое задание.')
