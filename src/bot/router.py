from aiogram import Dispatcher

from src.bot.callbacks import router as callbacks_router
from src.bot.handlers.start import router as start_router


def setup_router(dp: Dispatcher) -> None:
    dp.include_router(start_router)
    dp.include_router(callbacks_router)
