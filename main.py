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
from handlers.main_handlers import payment_router
load_dotenv()

tg_bot_token = os.getenv("TOKEN")
print(tg_bot_token)
dp = Dispatcher()



#Вывод

@dp.callback_query(F.data == "btn_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Меню Вывода ")
    await callback.message.edit_text("Меню Вывода",reply_markup=withdraw_menu)

@dp.callback_query(F.data == "btn_steam_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Вывод в Steam")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/w.png"), caption="Вывод в процессе, пожалуйста ожидайте")
    await callback.message.edit_media(media, reply_markup=withdraw_menu_img)

@dp.callback_query(F.data == "btn_visa_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Вывод по реквезитам")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/w.png"), caption="Вывод в процессе, пожалуйста ожидайте")
    await callback.message.edit_media(media, reply_markup=withdraw_menu_img)
    
@dp.callback_query(F.data == "btn_trc_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Вывод TRC-20")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/w.png"), caption="Вывод в процессе, пожалуйста ожидайте")
    await callback.message.edit_media(media, reply_markup=withdraw_menu_img)






async def main():
    bot = Bot(token=tg_bot_token)
    dp.include_router(main_router) 
    dp.include_router(payment_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

    