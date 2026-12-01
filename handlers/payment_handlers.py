from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto, Message
from inline_buttons import *
from aiogram import Router,F

payment_router = Router()

@payment_router.callback_query(F.data == "btn_dep")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Меню пополнения ")
    await callback.message.edit_text("Меню Пополнения",reply_markup=dodep_menu)

#Оплата SBP
@payment_router.callback_query(F.data == "btn_sbp")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Оплата SBP")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/sbp.png"), caption="Отсканируйте QR-код для оплаты по SBP")
    await callback.message.edit_media(media, reply_markup=dodep_menu_img)


#Оплата visa
@payment_router.callback_query(F.data == "btn_visa")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Оплата visa")
    media = InputMediaPhoto(media=FSInputFile(path=f"img/visa.png"), caption="ВЕРНИ МАМИНУ КАРТОЧКУ! ")
    await callback.message.edit_media(media, reply_markup=dodep_menu_img)

#Оплата TRC-20
@payment_router.callback_query(F.data == "btn_crypto")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Оплата TRC-20")
    await callback.message.edit_text("Кошелек для перевода: 8708010020:AAEVwKYRfRu3ZGawJZs4oAyuxTIT963a2EY ", reply_markup=dodep_menu_img)
