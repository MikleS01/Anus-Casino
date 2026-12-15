from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


main_coin_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='ОРЕЛ'), KeyboardButton(text='РЕШКА')],
    [KeyboardButton(text="Выбрать Ставку"),KeyboardButton(text="ALL IN")],
    [KeyboardButton(text="Назад в Меню",icon_custom_emoji_id="5843680709926981861")]
],

resize_keyboard=True)
bet_coin_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Ввести свою сумму')],
    [KeyboardButton(text='1/2 Баланса')],[KeyboardButton(text='1/4 Баланса')],[KeyboardButton(text='1/8 Баланса')],
    [KeyboardButton(text="Назад в Меню",icon_custom_emoji_id="5843680709926981861")]
    
],
resize_keyboard=True)
