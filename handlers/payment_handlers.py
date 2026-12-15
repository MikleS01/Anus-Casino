from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto, Message
from inline_buttons import *
from aiogram import Router,F
from database import users_collection
payment_router = Router()

@payment_router.callback_query(F.data == "btn_dep")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Меню пополнения ")
    await callback.message.edit_text("Меню Пополнения",reply_markup=dodep_menu)

#Оплата SBP
@payment_router.callback_query(F.data == "btn_sbp")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Оплата SBP")
    user = users_collection.find_one(filter = {"id":callback.from_user.id})
    user_balance = user["balance"]
    media = InputMediaPhoto(
        media=FSInputFile(path=f"img/sbp.png"), 
        caption= f"В качестве компенсации зачислили вам 1$ на баланс \nВаш баланс составляет *{user_balance + 1}$*",
        parse_mode = "Markdown"
        )
    users_collection.update_one(filter={"id":callback.from_user.id},update={"$set": {"balance": user_balance + 1}})     
    await callback.message.edit_media(
        media, 
        reply_markup=dodep_menu_img,
        )

#Оплата visa
@payment_router.callback_query(F.data == "btn_visa")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Оплата visa")
    user = users_collection.find_one(filter = {"id":callback.from_user.id})
    user_balance = user["balance"]
    media = InputMediaPhoto(media=FSInputFile(path=f"img/visa.png"), 
        caption= f"В качестве компенсации зачислили вам 1$ на баланс \nВаш баланс составляет *{user_balance + 1}$*",
        parse_mode = "Markdown")
    await callback.message.edit_media(media, reply_markup=dodep_menu_img)

#Оплата TRC-20
@payment_router.callback_query(F.data == "btn_crypto")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Оплата TRC-20")
    user = users_collection.find_one(filter = {"id":callback.from_user.id})
    user_balance = user["balance"]
    await callback.message.edit_text(
        f"В качестве компенсации зачислили вам 1$ на баланс \nВаш баланс составляет *{user_balance + 1}$*",
        reply_markup=dodep_menu_img,
        parse_mode = "Markdown")
