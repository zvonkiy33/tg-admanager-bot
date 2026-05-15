from pathlib import Path

from aiogram.types import InlineKeyboardMarkup

from src.bot.keyboards import main_menu_keyboard


def test_main_menu_is_inline() -> None:
    assert isinstance(main_menu_keyboard(), InlineKeyboardMarkup)


def test_no_reply_keyboard_markup_for_main_ux() -> None:
    py_files = Path('src').rglob('*.py')
    content = '\n'.join(path.read_text(encoding='utf-8') for path in py_files)
    assert 'ReplyKeyboardMarkup' not in content


def test_callback_data_is_short() -> None:
    keyboard = main_menu_keyboard()
    for row in keyboard.inline_keyboard:
        for button in row:
            assert button.callback_data is not None
            assert len(button.callback_data) <= 32
