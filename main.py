# print("The project chat-Bot is here!")
# 8700870573:AAGPlOfuiacKO3g-VYGYGDGINAHW72bJN04
# =========================
# IMPORT
# =========================
# Import library and function for Chat Bot.
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message
from aiogram.filters import Command
from keyb import keyb, create_questions, create_menu, menu_game
from aiogram import F
from aiogram.types import CallbackQuery
from translations import texts
import asyncio
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
import re
from db import create_table, save_application

bot = Bot(
    token = '8700870573:AAGPlOfuiacKO3g-VYGYGDGINAHW72bJN04', # 'Your token BOTFATHER'
    default = DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher(storage=MemoryStorage())

# =========================
# MESSAGE HANDLERS
# =========================
# Handler the /start command 
user_languages = {}
# Create variable user_games - help us to save the game which select the user 
user_games = {}
@dp.message(Command("start"))
async def echo(message: Message):
    await message.answer(
        "Hello! 🖐️ Welcome!\n"
        "What language to speak do you prefer?\n"
        "Enter: RU or EN", reply_markup=keyb)
    
# =========================
# KEYBOARDS
# =========================
# Create language selection keyboard
@dp.message(F.text == "🇷🇺 RU")
async def russian(message: Message):
    user_languages[message.from_user.id] ="ru"
    await message.answer(
        texts["ru"]["wellcome"], #call the key ["wellcome"]
        reply_markup=create_menu("ru")
    )

@dp.message(F.text == "🇬🇧 EN")
async def english(message: Message):
    user_languages[message.from_user.id] ="en"
    await message.answer(
        texts["en"]["wellcome"], #call the key ["wellcome"]
        reply_markup=create_menu("en")
    )
# For each game(1-4) create the async functions. And use multilanguage.
# Game 1
@dp.message(F.text.in_([
        "Portal 2",
        "Портал 2",
    ]))
async def show_info(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
    #in variable user_games save the game which select the user
    user_games[message.from_user.id] = "portal"
    await message.answer(
        texts[language]["game"]["portal"]["name"], reply_markup=menu_game(language)
    )

# Game 2
@dp.message(F.text.in_([
        "Stardew Valley",
        "Долина Стардью",
    ]))
async def show_info(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
     #in variable user_games save the game which select the user
    user_games[message.from_user.id] = "stardew"
    await message.answer(
        texts[language]["game"]["stardew"]["name"], reply_markup=menu_game(language)
    )

# Game 3
@dp.message(F.text.in_([
        "Undertale",
        "Андертейл",
    ]))
async def show_info(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
     #in variable user_games save the game which select the user
    user_games[message.from_user.id] = "undertale"
    await message.answer(
        texts[language]["game"]["undertale"]["name"],reply_markup= menu_game(language)
    )

# Game 4
@dp.message(F.text.in_([
        "The Talos Principle 2",
        "Принцип Талоса 2",
    ]))
async def show_info(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
     #in variable user_games save the game which select the user
    user_games[message.from_user.id] = "talos"
    await message.answer(
        texts[language]["game"]["talos"]["name"], reply_markup=menu_game(language)
    )
 
# Easter
@dp.message(F.text.in_([
        "Пасхалки",
        "Easters",
    ]))
async def show_easter(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
    #get from variable user_games the name of game which select user. Create variable game.
    game = user_games.get(message.from_user.id)
    await message.answer(
        texts[language]["game"][game]["easters"]
    )

# walkthrough
@dp.message(F.text.in_([
        "полное прохождение",
        "full walkthrough",
    ]))
async def show_easter(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
    #get from variable user_games the name of game which select user. Create variable game.
    game = user_games.get(message.from_user.id)
    await message.answer(
        texts[language]["game"][game]["walkthrough"]
    )

# /question
@dp.message(Command("question"))
async def start(message: Message):
    language = user_languages.get(message.from_user.id, "ru")
    # Code how to debugging the data
    print("USER ID:", message.from_user.id)
    print("LANGUAGE:", language)
    print("TEXTS:", texts[language]["question_contact"]["welcome"])
     # Code how to debugging the data
    await message.answer(
        texts[language]["question"]["wellcome"],
        reply_markup=create_questions(language)
    )
    
@dp.callback_query(F.data == "add_channel")
async def add_channel(callback: CallbackQuery):
    language = user_languages.get(callback.from_user.id, "ru")
    await callback.answer()
    await callback.message.answer(
        texts[language]["question"]["add_channel"]
    )

@dp.callback_query(F.data == "no_channel")
async def add_channel(callback: CallbackQuery):
    language = user_languages.get(callback.from_user.id, "ru")
    await callback.answer()
    await callback.message.answer(
        texts[language]["question"]["no_channel"]
    )

class Registration(StatesGroup):
    name = State()
    number = State()
    date = State()

@dp.message(F.text.in_([
    "зарегестрироваться в чат боте",
    "register in chat bot"
]))
async def from_FSM(message:Message, state: FSMContext):
    language = user_languages.get(message.from_user.id, "ru")
    await message.answer(texts[language]["registration"]["name"])
    await state.set_state(Registration.name)

@dp.message(Command("registration"))
async def from_FSM(message:Message, state: FSMContext):
    await message.answer("Hi, enter your name please.")
    await state.set_state(Registration.name)

@dp.message(Registration.name)
async def from_FSM(message:Message, state: FSMContext):
    await message.answer("Ok, now enter your number.")
    await state.update_data(name=message.text)
    await state.set_state(Registration.number)

@dp.message(Registration.number)
async def name_FSM(message:Message, state: FSMContext):
    await message.answer("Thank you, enter please the data, when you want to start")
    await state.update_data(number=message.text)
    await state.set_state(Registration.date)

# =========================
# DATABASE
# =========================
# Save application to database
@dp.message(Registration.date)
async def name_FSM(message:Message, state: FSMContext):
    language = user_languages.get(message.from_user.id, "ru")
    date = message.text.strip()
    pattern = r"^\d{2}\.\d{2}\.\d{4}$"
    if not re.fullmatch(pattern, date):
        await message.answer("You enter date not correct? format is: DD.MM.YYYY")
        return
    await state.update_data(date=message.text)
    data = await state.get_data()
    save_application(
        telegram_id=message.from_user.id,
        name=data["name"],
        number=data["number"],
        date=data["date"]
    )
    await message.answer("Thank you, you request sent."), reply_markup=create_menu(language)
    await state.clear()

# =========================
# MESSAGE HANDLERS
# =========================
# When start work bot, call the function create_table()
async def main():
    create_table()
    await dp.start_polling(bot)

    # phone_number = "1234567890"
    # pattern = r"^\d{10}$"  
    # if re.match(pattern, phone_number):
    #     print("Correct phone number")
    # else:
    #     print("Incorrect phone number")

if __name__=="__main__":
    asyncio.run(main())