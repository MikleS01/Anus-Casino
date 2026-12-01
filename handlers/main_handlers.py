from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto, Message
from inline_buttons import *
from aiogram import Router,F

main_router = Router()

#Возврат в меню 
@main_router.callback_query(F.data == "btn_menu")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Назад в меню")
    await callback.message.edit_text("Главное меню Anus 777",reply_markup=main_menu)
    
@main_router.callback_query(F.data == "btn_menu_from_img")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Назад в меню")
    await callback.message.delete()
    await callback.message.answer("Главное меню Anus 777",reply_markup=main_menu)
    

#/start
@main_router.message(F.text=="/start")
async def cmd_start(message: Message):
    await message.delete()
    await message.answer("Добро пожаловать в Anus Casino", reply_markup=main_menu)

