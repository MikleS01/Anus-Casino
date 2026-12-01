from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto, Message
from inline_buttons import *
from aiogram import Router,F

withdraw_router = Router()

@withdraw_router.callback_query(F.data == "btn_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Меню Вывода ")
    await callback.message.edit_text("Меню Вывода",reply_markup=withdraw_menu)

@withdraw_router.callback_query(F.data == "btn_steam_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Вывод в Steam")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/w.png"), caption="Вывод в процессе, пожалуйста ожидайте")
    await callback.message.edit_media(media, reply_markup=withdraw_menu_img)

@withdraw_router.callback_query(F.data == "btn_visa_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Вывод по реквезитам")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/w.png"), caption="Вывод в процессе, пожалуйста ожидайте")
    await callback.message.edit_media(media, reply_markup=withdraw_menu_img)
    
@withdraw_router.callback_query(F.data == "btn_trc_w")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Вывод TRC-20")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/w.png"), caption="Вывод в процессе, пожалуйста ожидайте")
    await callback.message.edit_media(media, reply_markup=withdraw_menu_img)
