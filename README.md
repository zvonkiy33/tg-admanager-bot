# Учебный помощник / Домашка без нервов

## Что это за проект
MVP Telegram-бота для помощи родителям и школьникам с домашними заданиями.

## Возможности MVP
- U0: каркас проекта, команды fallback, inline-навигация.
- Основной UX — свободный ввод + inline-кнопки.

## Главный UX-принцип
Пользователь может просто отправить сообщение, а бот предлагает контекстные действия через inline-кнопки.

## Почему inline-кнопки, а не нижнее меню
Inline-кнопки всегда привязаны к текущему шагу сценария и не конфликтуют со свободным вводом.

## Стек
Python 3.11+, aiogram 3.x, pydantic-settings, python-dotenv, pytest.

## Установка
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Настройка .env
```bash
cp .env.example .env
```
Заполните `TELEGRAM_BOT_TOKEN`.

## Запуск локально
```bash
python main.py
```

## Команды бота
`/start`, `/menu`, `/new`, `/back`, `/help`, `/settings`, `/delete_history`

## Структура проекта
См. каталоги `src/` и `tests/`.

## Как устроены сценарии
На U0 реализованы базовые команды и callback-и: `nav:menu`, `task:new`, `settings:open`, `help:open`.

## Как устроены callback_data
Короткие строки формата `<scope>:<action>`, например `nav:menu`.

## Как запускать тесты
```bash
pytest
```

## Ограничения MVP
U0 не включает AI, фото/voice обработку и оплату.

## Roadmap
U1–U7 по ТЗ: intent-классификация, фото/voice, роли, проверка решения, лимиты, история.
