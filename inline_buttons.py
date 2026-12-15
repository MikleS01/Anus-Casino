from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from aiogram.types import CallbackQuery

main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Депай!", callback_data="btn_dep",style="success",icon_custom_emoji_id="5821077289185578407"),
       
    ],
    [
        InlineKeyboardButton(text="Играть", callback_data="btn_play",style="primary",icon_custom_emoji_id="5843973184314937720"),
        InlineKeyboardButton(text="Вывод", callback_data="btn_w",style="danger", icon_custom_emoji_id="5843973184314937720")

    ]
])




dodep_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Деп по СБП", callback_data="btn_sbp",style="success"),
        InlineKeyboardButton(text="МИP/VISA", callback_data="btn_visa",style="success"),
        InlineKeyboardButton(text="TRC-20", callback_data="btn_crypto",style="success")
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]
])




dodep_menu_img = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Деп по СБП", callback_data="btn_sbp",style="success"),
        InlineKeyboardButton(text="МИP/VISA", callback_data="btn_visa",style="success"),
        InlineKeyboardButton(text="TRC-20", callback_data="btn_crypto",style="success")
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu_from_img",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]
])




withdraw_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Вывод в стим", callback_data="btn_steam_w"),
        InlineKeyboardButton(text="Вывод TRC-20", callback_data="btn_trc_w")
    ],
    [
        InlineKeyboardButton(text="Вывод на мамину карту", callback_data="btn_visa_w"),
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]
])


withdraw_menu_img = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Вывод в стим", callback_data="btn_steam_w"),
        InlineKeyboardButton(text="Вывод TRC-20", callback_data="btn_trc_w")
    ],
    [
        InlineKeyboardButton(text="Вывод на мамину карту", callback_data="btn_visa_w"),
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu_from_img",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]
])

game_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Coin Flip", callback_data="btn_play_coin"),
        InlineKeyboardButton(text="Обезъяний Прокрут", callback_data="btn_play_spin"),
        InlineKeyboardButton(text="Камень-Ножницы-Бумага", callback_data="btn_play_rpc")
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]
])




game_menu_img = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Coin Flip", callback_data="btn_play_coin"),
    ],
    
    [
        InlineKeyboardButton(text="Обезъяний Прокрут", callback_data="btn_play_spin"),     
    ],
    
    [
        InlineKeyboardButton(text="Камень-Ножницы-Бумага", callback_data="btn_play_rpc")
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]
])

coin_menu_img =  InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="ОРЕЛ", callback_data="btn_male"),
        InlineKeyboardButton(text="РЕШКА", callback_data="btn_female")
    ],
    [
        InlineKeyboardButton(text="Выбрать Ставку", callback_data="btn_bet"),
        InlineKeyboardButton(text="ALL IN", callback_data="btn_play_spin"),
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]

])

Monkey_spin_img =  InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Крутить",callback_data="btn_spin")
    ],
    [
        InlineKeyboardButton(text="Выбор Ставки",callback_data="btn_bet")
    ],
    [
        InlineKeyboardButton(text="Назад в меню", callback_data="btn_menu",style="danger",icon_custom_emoji_id="5843680709926981861")
    ]

])

