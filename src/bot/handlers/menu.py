from aiogram.types import Message

from src.bot.keyboards import main_menu_keyboard


async def show_main_menu(message: Message) -> None:
    await message.answer(
        'Привет! Я помогу разобраться с домашкой без нервов.\n\n'
        'Можешь просто отправить:\n'
        '📸 фото задания,\n'
        '✍️ текст задания,\n'
        '🎤 голосовое сообщение,\n'
        '✅ решение ребёнка на проверку.\n\n'
        'Я объясню по шагам, помогу родителю объяснить ребёнку или дам подсказки ученику.',
        reply_markup=main_menu_keyboard(),
    )
