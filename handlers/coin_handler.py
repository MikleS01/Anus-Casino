from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto, Message
from inline_buttons import *
from aiogram import Router,F
import random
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
coin_router = Router()

@coin_router.callback_query(F.data == "btn_male")
async def handle_btn1(callback: CallbackQuery):
    image_paths = ["img/coin1.png","img/coin2.png"]
    await callback.answer("Games")
    random_img_path = random.choice(image_paths)
    media = InputMediaPhoto(media=FSInputFile(path=random_img_path), caption="Coin Flip")
    await callback.message.edit_text("Coin Flip | Монетка ",reply_markup=coin_menu_img)
load_dotenv()
tg_bot_token = os.getenv("TOKEN")
dp = Dispatcher(storage=MemoryStorage())

class States(StatesGroup):
    waiting_bet = State()