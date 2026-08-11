from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup

from aiogram.utils.keyboard import ReplyKeyboardBuilder

main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='/start'), KeyboardButton(text='/help'), 
         KeyboardButton(text='/mem'), KeyboardButton(text='Ничего'), 
         KeyboardButton(text='/menu')],
    ],
    resize_keyboard=True
)

# ------------------------------------------------------------------------------------------

main_buttons_builder = ReplyKeyboardBuilder()
main_buttons_builder.button(text='/start')
main_buttons_builder.button(text='/help')
main_buttons_builder.button(text='/menu')
main_buttons_builder.adjust(2, 1)

main_builder = main_buttons_builder.as_markup(resize_keyboard=True)

# ------------------------------------------------------------------------------------------

# INLINE-BUTTONS

menu_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Мем', callback_data='mem')],
        [InlineKeyboardButton(text='Помощь', callback_data='help')]
    ]
)
yes_no_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='ДАА', callback_data='yes')],
        [InlineKeyboardButton(text='неет', callback_data='no')]
    ]
)
menu_cafe_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='О нас', callback_data='about')]
    ]
)