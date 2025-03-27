from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from utils.database.database import Database

router = Router()


class FindMatch(StatesGroup):
    waiting_for_match_id = State()


@router.message(Command("find"))
async def find(message: Message, state: FSMContext):
    await message.answer("Введите ID матча: ")
    await state.set_state(FindMatch.waiting_for_match_id)


@router.message(StateFilter(FindMatch.waiting_for_match_id), F.text.isdigit())
async def process_match_id(message: Message, state: FSMContext, db: Database):
    match_id = int(message.text)
    match_info = db.find_match_by_id(match_id)

    if match_info:
        await message.answer(format_match_info(match_info))
    else:
        await message.answer("❌ Матч с таким ID не найден.")

    await state.clear()


@router.message(StateFilter(FindMatch.waiting_for_match_id))
async def invalid_match_id(message: Message):
    await message.answer("❌ Некорректный ID матча. Введите число.")


def format_match_info(match_info):
    return (
        f"✅ Информация о матче:\n\n"
        f"ID: {match_info['id']}\n"
        f"Режим: {match_info['mode']}\n"
        f"Результат: {match_info['result']}\n"
        f"Убийства Radiant: {match_info['radiant_kills']}\n"
        f"Убийства Dire: {match_info['dire_kills']}\n"
        f"Длительность: {match_info['duration']}\n"
        f"Герои Radiant: {match_info['radiant_heroes']}\n"
        f"Герои Dire: {match_info['dire_heroes']}"
    )
