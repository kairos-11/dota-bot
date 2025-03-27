from aiogram import Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from bot.keyboards import heroes_keyboard
from models.heroes_dict import heroes

router = Router()
user_teams = {}


@router.message(Command("match"))
async def start_match(message: Message):
    user_teams[message.from_user.id] = {"team1": [], "team2": [], "phase": 1}
    await message.answer(
        "Выбери 5 героев для первой команды:", reply_markup=heroes_keyboard(heroes)
    )


@router.callback_query(lambda c: c.data.startswith("pick_hero_"))
async def pick_hero(callback: CallbackQuery):
    user_id = callback.from_user.id
    hero_name = callback.data.split("_")[-1]

    if user_id not in user_teams:
        await callback.answer("Начни с команды /match")
        return

    user_data = user_teams[user_id]
    team = "team1" if user_data["phase"] == 1 else "team2"

    if hero_name in user_data[team]:
        await callback.answer("Этот герой уже выбран!")
        return

    user_data[team].append(hero_name)

    if len(user_data[team]) == 5:
        if user_data["phase"] == 1:
            user_data["phase"] = 2
            await callback.message.answer(
                "Теперь выбери 5 героев для второй команды:",
                reply_markup=heroes_keyboard(heroes),
            )
        else:
            await callback.message.answer(
                f"✅ Матч создан!\n\n<b>Первая команда:</b> {', '.join(user_data['team1'])}\n"
                f"<b>Вторая команда:</b> {', '.join(user_data['team2'])}",
                parse_mode="HTML",
            )
            del user_teams[user_id]
    else:
        await callback.message.edit_text(
            f"Выбрано: {', '.join(user_data[team])}\nВыбери еще:",
            reply_markup=heroes_keyboard(heroes),
        )


@router.callback_query(lambda c: c.data.startswith("page_"))
async def change_page(callback: CallbackQuery):
    """Листаем страницы героев"""
    page = int(callback.data.split("_")[-1])
    await callback.message.edit_reply_markup(reply_markup=heroes_keyboard(heroes, page))
