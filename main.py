import telebot
from telebot import types

TOKEN ="BOT_TOKEN"

bot = telebot.TeleBot(TOKEN)

# /start komandasi
@bot.message_handler(commands=['start'])
def start(message):

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = types.KeyboardButton("👤 Men haqimda")
    btn2 = types.KeyboardButton("💻 IT")
    btn3 = types.KeyboardButton("⚽ Sport")
    btn4 = types.KeyboardButton("📚 Hobby")

    markup.add(btn1, btn2)
    markup.add(btn3, btn4)

    bot.send_message(
        message.chat.id,
        f"""
👋 Assalomu alaykum {message.from_user.first_name}

🤖 Sherzod Karimboyev portfolio botiga xush kelibsiz!

/start bosganingiz uchun rahmat 😊
""",
        reply_markup=markup
    )

# Tugmalar ishlashi
@bot.message_handler(func=lambda message: True)
def handler(message):

    if message.text == "👤 Men haqimda":

        bot.send_message(
            message.chat.id,
            """
👤 Ism: Sherzod
📌 Familiya: Karimboyev
🎂 Yosh: 14
"""
        )

    elif message.text == "💻 IT":

        bot.send_message(
            message.chat.id,
            """
💻 Men IT sohasiga qiziqaman.

🐍 Python
🤖 Telegram Bot
🌐 Website yaratish
"""
        )

    elif message.text == "⚽ Sport":

        bot.send_message(
            message.chat.id,
            "⚽ Mening sevimli sportim — Futbol"
        )

    elif message.text == "📚 Hobby":

        bot.send_message(
            message.chat.id,
            "📚 Sevimli mashg‘ulotim — Kitob o‘qish"
        )

    else:

        bot.send_message(
            message.chat.id,
            "😊 Portfolio botga xush kelibsiz!"
        )

print("✅ Bot ishlayapti...")

bot.infinity_polling()