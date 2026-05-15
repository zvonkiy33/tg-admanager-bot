from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='📸 Как отправить задание', callback_data='help:howto')],
        [InlineKeyboardButton(text='✅ Проверить решение', callback_data='action:check')],
        [InlineKeyboardButton(text='🧠 Объяснить тему', callback_data='action:topic')],
        [InlineKeyboardButton(text='🎯 Потренироваться', callback_data='action:practice')],
        [InlineKeyboardButton(text='👨‍👩‍👧 Режим родителя', callback_data='role:parent')],
        [InlineKeyboardButton(text='🎒 Режим ученика', callback_data='role:student')],
        [InlineKeyboardButton(text='⚙️ Настройки', callback_data='settings:open')],
    ])


def settings_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='👨‍👩‍👧 Роль', callback_data='settings:role')],
        [InlineKeyboardButton(text='🎒 Класс ребёнка', callback_data='settings:grade')],
        [InlineKeyboardButton(text='🗣 Стиль объяснения', callback_data='settings:style')],
        [InlineKeyboardButton(text='🧾 История', callback_data='settings:history')],
        [InlineKeyboardButton(text='🗑 Очистить историю', callback_data='settings:clear')],
        [InlineKeyboardButton(text='🏠 Меню', callback_data='nav:menu')],
    ])


def back_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='⬅️ Назад', callback_data='nav:back')],
        [InlineKeyboardButton(text='🏠 Меню', callback_data='nav:menu')],
        [InlineKeyboardButton(text='🔄 Новое задание', callback_data='task:new')],
    ])
