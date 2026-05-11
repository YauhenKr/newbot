from aiogram import Bot, Dispatcher, executor, types
import yaml

from db import DataBase


bot = Bot(token='5685870777:AAFxVf3llw8yij4ZmZdCfsrI3AbFTJi9kio',)
dp = Dispatcher(bot)
db = DataBase('/home/Yauhen/Use_svae_bot/database.db')

admins_id = [
    655796453,
    580236257
]


@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    with open('/home/Yauhen/Use_svae_bot/categories.yaml', 'r', encoding="utf-8") as categories_file:
        if not db.user_exist(message.from_user.id):
            db.add_user(message.from_user.id)
        dict_names_of_buttons = yaml.load(categories_file, Loader=yaml.FullLoader)
        buttons = []
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        for button_name in dict_names_of_buttons.keys():
            buttons.append(types.KeyboardButton(button_name))
        markup.add(*buttons)
        await message.answer('Выберите категорию', reply_markup=markup)


@dp.message_handler(lambda message: '/count' not in message.text)
async def choose_farmers(message: types.Message):
    emoji = u"\U0001F39B"
    if not db.user_exist(message.from_user.id):
        db.add_user(message.from_user.id)

    with open('/home/Yauhen/Use_svae_bot/categories.yaml', 'r', encoding="utf-8") as categories_file:
        dict_names_of_buttons = yaml.load(categories_file, Loader=yaml.FullLoader)
        if message.text not in dict_names_of_buttons.keys():
            await message.answer(
                f'Друг, ты попал немного не туда. Чтобы вернуться к фермерам, нажми на четыре точки {emoji} в нижнем правом углу.'
            )
        chosen_category = dict_names_of_buttons[message.text]
    with open(f'/home/Yauhen/Use_svae_bot/farmers/{chosen_category}.yaml', 'r', encoding="utf-8") as farmers_file:
        dict_names_of_farmers = yaml.load(farmers_file, Loader=yaml.FullLoader)
        if dict_names_of_farmers is None:
            await message.answer(f'Пока в этой категории нету фермеров. Если вы знаете таких, сообщите нам.')
        buttons = []
        markup = types.InlineKeyboardMarkup(row_width=3)
        for name_of_button, info in dict_names_of_farmers.items():
            if 'url' in info:
                buttons.append(types.InlineKeyboardButton(name_of_button, info['url']))
            elif 'text' in info:
                buttons.append(types.InlineKeyboardButton(name_of_button, callback_data=f'{name_of_button}-{chosen_category}'))
        markup.add(*buttons)
        photo_1 = open(f'/home/Yauhen/Use_svae_bot/pictures/{chosen_category}.jpg', 'rb')
        await message.answer_photo(photo=photo_1, caption='Наши мастера в этой категории', reply_markup=markup)


@dp.message_handler(text='/count', chat_id=admins_id)
async def get_count_users(message: types.Message):
    users = len(db.get_users())
    await message.answer(f"Колькасць карыстальнікаў: {users}")


if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)