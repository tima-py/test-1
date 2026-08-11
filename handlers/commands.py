from aiogram.filters import Command
from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from config import bot

from handlers.buttons import main_buttons, main_builder, menu_inline, menu_cafe_inline

from db import main_db

router_commands = Router()

@router_commands.message(Command('start'))
async def start_command(message: Message, bot):
    await message.answer('Привет. Напиши своё имя ', reply_markup=menu_inline)
    await bot.send_message(chat_id=message.chat.id, text=f'Привет. Твой ID - {message.from_user.id}')


@router_commands.message(Command('help'))
async def help_command(message: Message):
    await message.answer('/start - старт бота \n/help - помощник ')


@router_commands.message(F.text == 'привет')
async def hello_command(message: Message):
    await message.answer('Hello')


@router_commands.message(Command('mem'))
async def mem_command(message: Message, bot):
    photo = FSInputFile('media/mem.png')
    await bot.send_photo(chat_id=message.chat.id, photo=photo)


@router_commands.callback_query(F.data == 'mem')
async def mem_command(call: CallbackQuery, bot):
    photo = FSInputFile('media/mem.png')
    await bot.send_photo(chat_id=call.message.chat.id, photo=photo)


@router_commands.message(Command('products'))
async def get_products(message: Message):
    products = await main_db.get_product_db()

    if not products:
        await message.answer('В базе товаров нет!')
    else:
        for name, price, description in products:
            await message.answer(f'Название - {name}\nЦена - {price}\nОписание - {description}')

@router_commands.message(Command('menu'))
async def get_products(message: Message):
    await message.answer('/menu - выводит списком все команды \n'
    '/drinks - выводит все напитки \n'
    '/about - краткое описание кафе\n'
    '/add_product - добавить продукт, напиток\n'
    'И если вы напишите "пока" - бот ответит "До встречи!"', reply_markup=menu_cafe_inline)
    await message.answer(
        'Основные кнопки на клавиатуре:',
        reply_markup=main_builder
    )

    


@router_commands.message(F.text == 'пока')
async def hello_command(message: Message):
    await message.answer('До встречи!')

@router_commands.message(Command('about'))
async def mem_command(bot):
    await bot.send_message(chat_id= bot.message.chat.id, text = """
        ☕ Уютное кафе с вкусной едой, ароматным кофе и приятной атмосферой.
        Отличное место для встреч, отдыха и хорошего настроения!
    """)


@router_commands.callback_query(F.data == 'about')
async def mem_command(call: CallbackQuery, bot):
    await bot.send_message(chat_id=call.message.chat.id, text = """
        ☕ Уютное кафе с вкусной едой, ароматным кофе и приятной атмосферой. 
        Отличное место для встреч, отдыха и хорошего настроения!
    """)

@router_commands.message(Command('drinks'))
async def get_products(message: Message):
    products = await main_db.get_product_db()

    if not products:
        await message.answer('Меню пока пустое')
    else:
        for name, price, description in products:
            await message.answer(f'Название - {name}\nЦена - {price}\nОписание - {description}')
