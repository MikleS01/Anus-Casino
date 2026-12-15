from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.types import Message, BotCommand
from aiogram import Bot, Dispatcher, F
import asyncio
import os 
from dotenv import load_dotenv 
from random import randint,choice
from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto
from inline_buttons import *
from handlers.main_handlers import main_router
from handlers.payment_handlers import payment_router
from handlers.withdraw_handlers import withdraw_router
from handlers.game_handlers import game_router
load_dotenv()

tg_bot_token = os.getenv("TOKEN")
print(tg_bot_token)
dp = Dispatcher()



#Вывод






async def main():
    bot = Bot(token=tg_bot_token)
    dp.include_router(game_router)
    dp.include_router(main_router) 
    dp.include_router(payment_router)
    dp.include_router(withdraw_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

    