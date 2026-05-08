import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Твой токен
API_TOKEN = '8693089111:AAHtjJZR36Gmi_ZfJBpupeseOzn7NJrzqUY'

logging.basicConfig(level=logging.INFO, stream=sys.stdout)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def language_keyboard():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="Русский 🇷🇺", callback_data="lang_ru"),
        InlineKeyboardButton(text="English 🇬🇧", callback_data="lang_en")
    )
    return builder.as_markup()

def main_menu(lang):
    builder = InlineKeyboardBuilder()
    if lang == "ru":
        builder.row(InlineKeyboardButton(text="Рафтинг", callback_data="rafting_menu"))
        builder.row(InlineKeyboardButton(text="Трансфер-экскурсия", callback_data="transfer_menu"))
        builder.row(InlineKeyboardButton(text="Связь с менеджером (если ничего не подошло)", callback_data="manager_ru"))
    else:
        builder.row(InlineKeyboardButton(text="Rafting", callback_data="rafting_menu"))
        builder.row(InlineKeyboardButton(text="Transfer-excursion", callback_data="transfer_menu"))
        builder.row(InlineKeyboardButton(text="Contact manager (if nothing fits)", callback_data="manager_en"))
    return builder.as_markup()

def rafting_keyboard(lang):
    builder = InlineKeyboardBuilder()
    if lang == "ru":
        builder.row(InlineKeyboardButton(text="Арагви (поселок Пасанаури)", callback_data="aragvi"))
        builder.row(InlineKeyboardButton(text="Рафтинг по Куре (рядом с Боржоми)", callback_data="kura"))
        builder.row(InlineKeyboardButton(text="Рафтинг по Риони (рядом с Кутаиси)", callback_data="rioni"))
    else:
        builder.row(InlineKeyboardButton(text="Aragvi (Pasanauri)", callback_data="aragvi"))
        builder.row(InlineKeyboardButton(text="Kura (near Borjomi)", callback_data="kura"))
        builder.row(InlineKeyboardButton(text="Rioni (near Kutaisi)", callback_data="rioni"))
    return builder.as_markup()

def transfer_keyboard(lang):
    builder = InlineKeyboardBuilder()
    if lang == "ru":
        builder.row(InlineKeyboardButton(text="Из Тбилиси в Батуми", callback_data="tbi_bat"))
        builder.row(InlineKeyboardButton(text="Из Батуми в Тбилиси", callback_data="bat_tbi"))
    else:
        builder.row(InlineKeyboardButton(text="From Tbilisi to Batumi", callback_data="tbi_bat"))
        builder.row(InlineKeyboardButton(text="From Batumi to Tbilisi", callback_data="bat_tbi"))
    return builder.as_markup()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Please choose your language:", reply_markup=language_keyboard())

@dp.callback_query()
async def handle_callbacks(callback: types.CallbackQuery):
    data = callback.data
    
    if data.startswith("lang_"):
        lang = data.split("_")[1]
        text = "Какой тур вы хотите подобрать?" if lang == "ru" else "Which tour would you like to choose?"
        await callback.message.answer(text, reply_markup=main_menu(lang))

    elif data == "rafting_menu":
        lang = "ru" if "Какой" in callback.message.text else "en"
        text = "Наши рафт-маршруты:" if lang == "ru" else "Our rafting routes:"
        await callback.message.answer(text, reply_markup=rafting_keyboard(lang))

    elif data == "transfer_menu":
        lang = "ru" if "Какой" in callback.message.text else "en"
        text = "Направления:" if lang == "ru" else "Directions:"
        await callback.message.answer(text, reply_markup=transfer_keyboard(lang))

    elif data == "manager_ru":
        await callback.message.answer("Номер телефона: +995 555 701 999\nТелеграм: @GeturGeo")

    elif data == "manager_en":
        await callback.message.answer("Phone number: +995 555 701 999\nTelegram: @GeturGeo")

    elif data in ["aragvi", "kura", "rioni", "tbi_bat", "bat_tbi"]:
        msg = "✅ Отличный выбор! Мы готовим для вас информацию." if "Какой" in callback.message.text else "✅ Great choice! We are preparing information for you."
        await callback.message.answer(msg)
    
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
