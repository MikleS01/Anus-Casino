from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto, Message
from inline_buttons import *
from aiogram import Router,F

game_router = Router()
@game_router.callback_query(F.data == "btn_play")
async def handle_btn1(callback: CallbackQuery):
    await callback.message.edit_text("Меню игр",reply_markup=game_menu_img)
    
@game_router.callback_query(F.data == "btn_play_coin")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Games")
    await callback.message.edit_text("Coin Flip",reply_markup=coin_menu_img)


@game_router.callback_query(F.data == "btn_play_spin")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Games")
    await callback.message.edit_text("Monkey Spin",reply_markup=dodep_menu)


@game_router.callback_query(F.data == "btn_play_rpc")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Games")
    await callback.message.edit_text("Камень Ножницы Бумага ",reply_markup=dodep_menu)



