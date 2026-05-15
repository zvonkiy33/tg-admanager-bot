from aiogram.types import Message


async def delete_history_placeholder(message: Message) -> None:
    await message.answer('История очищена (пока заглушка U0).')
