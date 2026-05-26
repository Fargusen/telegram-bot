import asyncio
import json
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

# =========================
# ТОКЕН БОТА
# =========================
BOT_TOKEN = "8970463002:AAFpHIpXkR9P6ImyO60ps1o5Rr7zopP3SdY"

# =========================
# ТВОЙ TELEGRAM ID (куда приходят заявки)
# =========================
ADMIN_ID = 434998980

# =========================
# USERS FILE
# =========================
USERS_FILE = "users.json"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

user_waiting = set()


# =========================
# КНОПКА
# =========================
def get_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔥 Получить скидку",
                    callback_data="get_discount"
                )
            ]
        ]
    )


# =========================
# USERS LOAD
# =========================
def load_users():
    if not os.path.exists(USERS_FILE):
        return []

    with open(USERS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# =========================
# USERS SAVE
# =========================
def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)


# =========================
# START (первый экран)
# =========================
@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "🔥 Скидка на товары Hoff\n\n"
        "Отправь артикул товара и мы проверим твою скидку 👇",
        reply_markup=get_keyboard()
    )


# =========================
# НАЖАТИЕ КНОПКИ
# =========================
@dp.callback_query(F.data == "get_discount")
async def get_discount(callback: CallbackQuery):

    user_waiting.add(callback.from_user.id)

    await callback.message.answer(
        "📦 Отправь артикул товара (номер или код)\n"
        "и мы проверим твою скидку 🔥"
    )

    await callback.answer()


# =========================
# ПОЛУЧЕНИЕ АРТИКУЛА
# =========================
@dp.message()
async def get_article(message: Message):

    user_id = message.from_user.id
    username = message.from_user.username
    text = message.text

    if user_id not in user_waiting:
        return

    user_waiting.remove(user_id)

    # отправка тебе
    await bot.send_message(
        ADMIN_ID,
        "🔥 НОВАЯ ЗАЯВКА НА СКИДКУ\n\n"
        f"👤 @{username}\n"
        f"📦 Артикул: {text}"
    )

    await message.answer(
        "✅ Отлично! Мы уже проверяем твой артикул 🔥"
    )


# =========================
# ЗАПУСК БОТА
# =========================
async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    import os

TOKEN = os.getenv("8970463002:AAFpHIpXkR9P6ImyO60ps1o5Rr7zopP3SdY")