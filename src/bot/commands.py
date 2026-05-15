from aiogram import Bot
from aiogram.types import BotCommand


async def set_bot_commands(bot: Bot) -> None:
    commands = [
        BotCommand(command='start', description='Запустить бота'),
        BotCommand(command='menu', description='Открыть меню'),
        BotCommand(command='new', description='Новое задание'),
        BotCommand(command='back', description='Назад'),
        BotCommand(command='help', description='Помощь'),
        BotCommand(command='settings', description='Настройки'),
        BotCommand(command='delete_history', description='Очистить историю'),
    ]
    await bot.set_my_commands(commands)
