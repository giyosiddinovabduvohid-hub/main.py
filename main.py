import telebot
from telebot import types
import re

# @BotFather'dan olgan tokeningizni shu yerga qo'ying
TOKEN = "8520294318:AAErzHmH3JvfrCQ4L_uxcI43teIcptAXvEE"
bot = telebot.TeleBot(TOKEN)

# /start buyrug'i bosilganda
@bot.message_handler(commands=['start'])
def start_message(message):
    user_name = message.from_user.first_name
    
    welcome_text = (
        f"*{user_name}* 👋 Botga xush kelibsiz!\n\n"
        "Sport Tashabbusga ovoz bering va pul ishlang\n\n"
        "🔗 Odam chaqirganiz uchun ham pul beriladi\n\n"
        "🤝 Nechta raqamingiz bo'lsa ham hammasidan ovoz bersa bo'ladi.\n\n"
        "💸 TO'LVLAR KANALI: @openbudgettolovlari\n\n"
        "👇 *Ovoz berish uchun bosing!* 👇"
    )
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_vote = types.KeyboardButton("🗳 Ovoz berish")
    markup.add(btn_vote)
    
    bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown", reply_markup=markup)

# "Ovoz berish" tugmasi bosilganda
@bot.message_handler(func=lambda message: message.text == "🗳 Ovoz berish")
def ask_phone(message):
    instruction_text = (
        "📞 Ovoz berish uchun telefon raqamni kiriting:\n\n"
        "Telefon raqami `+998991234567` yoki `991234567` formatida kiritilishi kerak."
    )
    msg = bot.send_message(message.chat.id, instruction_text, parse_mode="Markdown")
    bot.register_next_step_handler(msg, process_phone_number)

# Telefon raqamini qabul qilish va tekshirish
def process_phone_number(message):
    phone = message.text
    phone_pattern = r"^(\+?998)?\s?(90|91|93|94|95|97|98|99|33|88|77)\s?\d{3}\s?\d{2}\s?\d{2}$"
    
    if re.match(phone_pattern, phone):
        bot.send_message(message.chat.id, "Bot faol emas, iltimos keyinroq urinib ko'ring!")
    else:
        msg = bot.send_message(message.chat.id, "❌ Noto'g'ri raqam formati. Qaytadan kiriting:")
        bot.register_next_step_handler(msg, process_phone_number)

if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling()