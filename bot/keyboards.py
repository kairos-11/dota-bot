from math import ceil

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

HEROES_PER_PAGE = 10


def heroes_keyboard(heroes, page=0):
    heroes_list = list(heroes.items())
    total_pages = ceil(len(heroes_list) / HEROES_PER_PAGE)
    start = page * HEROES_PER_PAGE
    end = start + HEROES_PER_PAGE
    buttons = [
        [
            InlineKeyboardButton(
                text=hero.replace("-", " ").title(),
                callback_data=f"pick_hero_{hero}",
            )
        ]
        for hero, hero_id in heroes_list[start:end]
    ]
    nav_buttons = []
    if page > 0:
        nav_buttons.append(
            InlineKeyboardButton(text="⬅ Назад", callback_data=f"page_{page-1}")
        )
    if page < total_pages - 1:
        nav_buttons.append(
            InlineKeyboardButton(text="Вперёд ➡", callback_data=f"page_{page+1}")
        )

    if nav_buttons:
        buttons.append(nav_buttons)

    return InlineKeyboardMarkup(inline_keyboard=buttons)
