from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from db import main_db

router_fsm = Router()

class AddProduct(StatesGroup):
    name = State()
    price = State()
    description = State()


@router_fsm.message(Command('add_product'))
async def add_start_fsm(message: Message, state: FSMContext):
    await message.answer('Введите название товара:')
    await state.set_state(AddProduct.name)

@router_fsm.message(AddProduct.name)
async def add_name(message: Message, state: FSMContext):
    if not message.text:
        await message.answer('Название должно быть текстом. Попробуйте еще раз:')
        return
    await state.update_data(name=message.text)
    await message.answer('Введите цену товара')
    await state.set_state(AddProduct.price)

@router_fsm.message(AddProduct.price)
async def add_price(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer('Цена должна быть числом. Попробуйте еще раз')
        return
    await state.update_data(price=message.text)
    await message.answer('Введите описание для данного товара:')
    await state.set_state(AddProduct.description)

@router_fsm.message(AddProduct.description)
async def add_description(message: Message, state: FSMContext):
    data = await state.update_data(description=message.text)

    await message.answer(
        f"Товар добавлен!\n"
        f"Название товара - {data['name']}\n"
        f"Цена: {data['price']}\n"
        f"Описание: {data['description']}"
    )

    await main_db.add_product_db(name_product=data['name'], price=data['price'], description=data['description'])

    await state.clear()