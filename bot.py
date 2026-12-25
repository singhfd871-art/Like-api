import os
import requests
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN", "9099178890:AAGedejXWgnxETXRacp1gFopWX7G46y5rBg")
API_BASE = "http://127.0.0.1:5001"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(
        message,
        "বট চালু আছে! রিকোয়েস্ট পাঠাতে লিখুন:\n"
        "/like UID SERVER\n"
        "উদাহরণ: /like 12345678 bd"
    )

@bot.message_handler(commands=["like"])
def handle_like(message):
    parts = message.text.split()
    if len(parts) < 3:
        bot.reply_to(message, "সঠিক ফরম্যাট: /like <uid> <server>\nউদাহরণ: /like 12345678 bd")
        return

    uid = parts[1]
    server = parts[2]
    url = f"{API_BASE}/like?uid={uid}&server_name={server}"

    try:
        res = requests.get(url, timeout=30)
        bot.reply_to(message, f"Response:\n{res.text[:3500]}")
    except Exception as e:
        bot.reply_to(message, f"API কল করতে সমস্যা হয়েছে: {e}")

print("Telegram bot is running...")
bot.infinity_polling()
