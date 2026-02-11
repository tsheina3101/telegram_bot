import telebot
import pandas as pd
from telebot import types


TOKEN = '8579452054:AAFrqYK0QI9gjYM5mZLdLq1igXxvPqF7M7U'
bot = telebot.TeleBot(TOKEN)

# Загрузка данных из CSV файла
data = pd.read_csv('prices.csv')


# Функция для создания основного меню
def main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Поиск по дате")
    btn2 = types.KeyboardButton("Поиск по цене")
    btn3 = types.KeyboardButton("Выход")
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id, "Выберите действие:", reply_markup=markup)


# Функция для поиска по дате
def date_menu(message):
    unique_dates = data['Дата'].unique() # выбор уникальных дат
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for date in unique_dates: # создание меню с кнопками-датами
        btn = types.KeyboardButton(date)
        markup.add(btn)
    btn_back = types.KeyboardButton("Назад") # кнопка для возврата
    markup.add(btn_back)
    bot.send_message(message.chat.id, "Выберите дату:", reply_markup=markup)


# Функция для обработки выбора даты
def handle_date_selection(message):
    selected_date = message.text
    filtered_data = data[data['Дата'] == selected_date]
    if not filtered_data.empty:
        response = filtered_data.to_string(index=False)
    else:
        response = "Нет данных за эту дату."
    bot.send_message(message.chat.id, response)
    main_menu(message)


# Функция для поиска по цене
def price_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Менее 1500000")
    btn2 = types.KeyboardButton("От 1500000 до 1700000")
    btn3 = types.KeyboardButton("От 1700000 до 1900000")
    btn4 = types.KeyboardButton("Более 1900000")
    btn_back = types.KeyboardButton("Назад")
    markup.add(btn1, btn2, btn3, btn4, btn_back)
    bot.send_message(message.chat.id, "Выберите диапазон цен:", reply_markup=markup)


# Функция для обработки выбора диапазона цен
def handle_price_selection(message):
    if message.text == "Менее 1500000":
        price_limit = 1500000
        filtered_data = data[data['Стоимость'] < price_limit]
    elif message.text == "От 1500000 до 1700000":
        filtered_data = data[(data['Стоимость'] >= 1500000) & (data['Стоимость'] < 1700000)]
    elif message.text == "От 1700000 до 1900000":
        filtered_data = data[(data['Стоимость'] >= 1700000) & (data['Стоимость'] < 1900000)]
    elif message.text == "Более 1900000":
        filtered_data = data[data['Стоимость'] > 1900000]

    if not filtered_data.empty:
        response = filtered_data.to_string(index=False)
    else:
        response = "Нет данных в этом диапазоне."

    bot.send_message(message.chat.id, response)
    main_menu(message)


@bot.message_handler(commands=['start'])
def start_bot(message):
    main_menu(message)


@bot.message_handler(func=lambda message: message.text == "Поиск по дате")
def search_by_date(message):
    date_menu(message)


@bot.message_handler(func=lambda message: message.text in data['Дата'].unique())
def date_selection(message):
    handle_date_selection(message)


@bot.message_handler(func=lambda message: message.text == "Поиск по цене")
def search_by_price(message):
    price_menu(message)


@bot.message_handler(
    func=lambda message: message.text in ["Менее 1500000", "От 1500000 до 1700000", "От 1700000 до 1900000",
                                          "Более 1900000"])
def price_selection(message):
    handle_price_selection(message)


@bot.message_handler(func=lambda message: message.text == "Назад")
def back_to_main_menu(message):
    main_menu(message)


@bot.message_handler(func=lambda message: message.text == "Выход")
def exit_bot(message):
    bot.send_message(message.chat.id, "Спасибо за использование бота!")
    # Здесь можно добавить команду для завершения бота, если нужно


# Запуск бота
bot.polling(none_stop=True)