import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8088559880:AAEN5s4h3czgVCSuwOWS2pSkSEkj8HkLl2g"
bot = telebot.TeleBot("8088559880:AAEN5s4h3czgVCSuwOWS2pSkSEkj8HkLl2g")

# Tugma panelini yaratish
markup = ReplyKeyboardMarkup(resize_keyboard=True)
btn1 = KeyboardButton("Kvadrat")
btn2 = KeyboardButton("Kub")
markup.add(btn1, btn2)

# /start komandasi
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Tugmalardan birini tanlang:", reply_markup=markup)

# Tugma bosilganda
@bot.message_handler(func=lambda message: True)
def process(message):
    if message.text.lower() == "kvadrat":
        msg = bot.send_message(message.chat.id, "Sonni kiriting:")
        bot.register_next_step_handler(msg, square)
    elif message.text.lower() == "kub":
        msg = bot.send_message(message.chat.id, "Sonni kiriting:")
        bot.register_next_step_handler(msg, cube)
    else:
        bot.send_message(message.chat.id, "Iltimos, tugmalardan birini bosing: Kvadrat yoki Kub")

# Kvadrat hisoblash
def square(message):
    try:
        num = float(message.text)
        bot.send_message(message.chat.id, f"{num} ning kvadrati Sardorni {num**2} ta ***🍑ga teng.")
    except:
        bot.send_message(message.chat.id, "Iltimos, son kiriting!")

# Kub hisoblash
def cube(message):
    try:
        num = float(message.text)
        bot.send_message(message.chat.id, f"{num} ning kubi Sardorni {num**3}ta ***🍑ga teng.")
    except:
        bot.send_message(message.chat.id, "Iltimos, son kiriting!")

bot.polling(none_stop=True)
