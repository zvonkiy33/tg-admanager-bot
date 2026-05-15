from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.handlers.menu import show_main_menu
from src.bot.handlers.settings import show_settings

router = Router()


@router.callback_query(F.data == 'nav:menu')
async def nav_menu(callback: CallbackQuery) -> None:
    await callback.answer()
    await show_main_menu(callback.message)


@router.callback_query(F.data == 'task:new')
async def task_new(callback: CallbackQuery) -> None:
    await callback.answer('Новый сценарий начат')
    await callback.message.answer('Ок! Пришли новое задание текстом, фото или голосом.')


@router.callback_query(F.data == 'settings:open')
async def settings_open(callback: CallbackQuery) -> None:
    await callback.answer()
    await show_settings(callback.message)


@router.callback_query(F.data == 'help:open')
@router.callback_query(F.data == 'help:howto')
async def help_open(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.answer(
        'Просто пришли следующим сообщением фото задания. Можно также написать задание текстом или отправить голосовое.',
    )
