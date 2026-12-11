from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from translations import texts

keyb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🇷🇺 RU"),
            KeyboardButton(text="🇬🇧 EN"),
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=True)

# For all buttons you need to use  variable - language and all need key: list_game, game_1.
# Which gives from file traanslation.py from dictionary - texts
def create_menu(language):
    list_game = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text=texts[language]["list_game"]["game_1"]),
            KeyboardButton(text=texts[language]["list_game"]["game_2"])
        ],
        [
            KeyboardButton(text=texts[language]["list_game"]["game_3"]),
            KeyboardButton(text=texts[language]["list_game"]["game_4"])
        ],
        [
            KeyboardButton(text=texts[language]["menu"]["news"]),
            KeyboardButton(text=texts[language]["menu"]["registration"])
        ]
    ],
    resize_keyboard=True
    )
    return list_game

# For all buttons you need to use  variable language and all need key: game_play, easters, learn_play_game.
# Which gives from file traanslation.py from dictionary - texts
def menu_game(language):
    game_play = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text=texts[language]["game_play"]["easters"]),
            KeyboardButton(text=texts[language]["game_play"]["learn_play_game"])


        ],
    ],
    resize_keyboard=True
    )
    return game_play

def create_questions(language):
    question =  InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Add me",
                    callback_data="add_channel"
                )
            ],
            [
                InlineKeyboardButton(
                    text="No I don't",
                    callback_data="no_channel"
                )
            ]
        ]
    )
    return question
   