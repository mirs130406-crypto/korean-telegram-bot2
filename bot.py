import telebot
from telebot import types

TOKEN = "8383437132:AAHbeVQU_J-8P3Q-9R11ZhkCGYqYH-ZnPh4"
bot = telebot.TeleBot(TOKEN)

# /start menyu
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("📘 1-dars", "📗 2-dars")
    markup.row("📕 3-dars", "📙 4-dars")
    markup.row("📒 5-dars", "📝 6-dars")

    bot.send_message(
        message.chat.id,
        "🇰🇷 *Hangul kursi*\n\nDarsni tanlang 👇",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# 1-dars
@bot.message_handler(func=lambda m: m.text == "📘 1-dars")
def lesson1(message):
    bot.send_message(
        message.chat.id,
        "📘 *1-dars: Undoshlar*\n\n"
        "ㄱ g/k\nㄴ n\nㄷ d/t\nㄹ r/l\nㅁ m\nㅂ b/p\nㅅ s\nㅇ -/ng\nㅈ j\nㅊ ch\nㅋ k\nㅌ t\nㅍ p\nㅎ h",
        parse_mode="Markdown"
    )

# 2-dars
@bot.message_handler(func=lambda m: m.text == "📗 2-dars")
def lesson2(message):
    bot.send_message(
        message.chat.id,
        "📗 *2-dars: Unlilar*\n\n"
        "ㅏ a\nㅓ eo\nㅗ o\nㅜ u\nㅡ eu\nㅣ i",
        parse_mode="Markdown"
    )

# 3-dars
@bot.message_handler(func=lambda m: m.text == "📕 3-dars")
def lesson3(message):
    bot.send_message(
        message.chat.id,
        "📕 *3-dars: Qo‘shma unlilar*\n\n"
        "ㅐ ae\nㅔ e\nㅑ ya\nㅕ yeo\nㅛ yo\nㅠ yu",
        parse_mode="Markdown"
    )

# 4-dars
@bot.message_handler(func=lambda m: m.text == "📙 4-dars")
def lesson4(message):
    bot.send_message(
        message.chat.id,
        "📙 *4-dars: Batchim (oxirgi undosh)*\n\n"
        "박 pak\n집 jip\n국 guk\n발 bal",
        parse_mode="Markdown"
    )

# 5-dars
@bot.message_handler(func=lambda m: m.text == "📒 5-dars")
def lesson5(message):
    bot.send_message(
        message.chat.id,
        "📒 *5-dars: O‘qish qoidalari*\n\n"
        "ㄱ → k / g\nㅂ → p / b\nㄷ → t / d",
        parse_mode="Markdown"
    )

# 6-dars
@bot.message_handler(func=lambda m: m.text == "📝 6-dars")
def lesson6(message):
    bot.send_message(
        message.chat.id,
        "📝 *6-dars: Mashqlar*\n\n"
        "1️⃣ 가 나 다 o‘qing\n2️⃣ 박 → pak\n3️⃣ 집 → jip",
        parse_mode="Markdown"
    )

print("Bot ishga tushdi...")
bot.polling(none_stop=True, interval=2, timeout=30)