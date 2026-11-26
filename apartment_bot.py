from apartment_logic import search_apartments, data
import telebot
from telebot import types

bot = telebot.TeleBot("")
user_data = {}


@bot.message_handler(commands=["start"])
def start_command(message):
    text = ""
    for apt in data:
        text += f"Район: {apt['district']}\n Комнаты: {apt['rooms']}\n Цена: {apt['price']}\n"
    bot.send_message(message.chat.id, text)
    main_menu(message.chat.id)


def main_menu(chat_id, message_id=None):
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton(text="Найти квартиру.", callback_data="search_apt")
    markup.add(btn1)

    if message_id is None:
        bot.send_message(chat_id, "выберите действие", reply_markup=markup)
    else:
        bot.edit_message_text(chat_id=chat_id,
                              message_id=message_id,
                              text="выберите действие",
                              reply_markup=markup)



@bot.callback_query_handler(func=lambda call: call.data == "search_apt")
def callback_handler(call):
    bot.answer_callback_query(call.id)
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(text="Юнусабад", callback_data="ray_Юнусабад")
    btn2 = types.InlineKeyboardButton(text="Чиланзар", callback_data="ray_Чиланзар")
    btn3 = types.InlineKeyboardButton(text="Мирабад", callback_data="ray_Мирабад")
    markup.row(btn, btn2, btn3)
    back = types.InlineKeyboardButton(text="Назад", callback_data="go_back")
    markup.add(back)
    bot.edit_message_text(chat_id=call.message.chat.id,
                          message_id=call.message.message_id,
                          text="выберите район",
                          reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("ray"))

def ray_handler(call):
    user_data[call.message.chat.id] = {"ray": call.data.split("_")[1]}
    bot.answer_callback_query(call.id)
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(text="До 500$", callback_data="price_500")
    btn2 = types.InlineKeyboardButton(text="До 1000$", callback_data="price_1000")
    markup.row(btn, btn2)

    bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text="Выберите цену", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("price"))
def price_handler(call):
    # print("Клик пойман:", call.data)
    bot.answer_callback_query(call.id)
    max_price = int(call.data.split("_")[1])
    district = user_data[call.message.chat.id]["ray"]
    results = search_apartments(district, max_price)
    text = ""
    if results:
        for apt in results:
            text+=f"Район: {apt['district']}\n Комнаты: {apt['rooms']}\n Цена: {apt['price']}\n"
    else:
        text = "По вашему запросу ничего не найдено"
    bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=text)
    markup = types.InlineKeyboardMarkup()
    back = types.InlineKeyboardButton(text="В начало", callback_data="go_back")
    markup.add(back)

@bot.callback_query_handler(func=lambda call: call.data == "go_back")
def go_back(call):
    bot.answer_callback_query(call.id)
    main_menu(call.message.chat.id, call.message.message_id)
    markup = types.InlineKeyboardMarkup()
    back = types.InlineKeyboardButton(text="В начало", callback_data="go_back")
    markup.add(back)

bot.infinity_polling()

# def get_district_step(message):
#     district = message.text
#     bot.send_message(message.chat.id, f"вы ввели {district}")
#     user_data[message.chat.id] = {"district": message.text.strip()}
#     markup2 = types.InlineKeyboardMarkup()
#
#     btn2 = types.InlineKeyboardButton(text="1 комната ", callback_data="room_1")
#     btn3 = types.InlineKeyboardButton(text="2 комнаты", callback_data="room_2")
#     btn4 = types.InlineKeyboardButton(text="3 комнаты", callback_data="room_3")
#     markup2.row(btn2, btn3, btn4)
#
#     bot.send_message(message.chat.id, "выберите кол-во комнат", reply_markup=markup2)

# @bot.callback_query_handler(func=lambda call: call.data.startswith("room"))
# def get_rooms_call(call):
#     user_data[call.message.chat.id]["rooms"] = int(call.data.split("_")[1])
#
#     msg = bot.send_message(call.message.chat.id, "Введите максимальную цену:")
#     bot.register_next_step_handler(msg, get_price_step)
#     bot.answer_callback_query(call.id)

# def get_price_step(message):
#     district = user_data[message.chat.id]["district"]
#     rooms = user_data[message.chat.id]["rooms"]
#     max_price = int(message.text.strip())
#     search_apartments(district, rooms, max_price)




