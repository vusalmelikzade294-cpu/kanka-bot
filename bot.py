import os
import threading
from flask import Flask
import telebot
import random

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot işləyir kanka!"

SOYUSLER = [
    "Ay səni şirin, get dərsini oxu kanka 😂",
    "Sənə nə deyim e, sən özün bir dənəsən 😅",
    "Ay kanka sən hələ də burdasan? Get yat da 😂",
    "Səni görən kimi telefonum dondu e 😭😂",
    "Kanka sən elə bil WiFi-siz telefonsan, heç bir işə yaramırsan 😂",
    "Ay səni ağıllı, get güzgüyə bax, özün güləcəksən 😂"
]

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salam kanka! 😎 Mən Soy Məni Kanka botuyam.\n\nMənə 'salam' yaz, ya da 'söy məni' yaz, gör nə olur 😂")

@bot.message_handler(func=lambda m: True)
def cavab(message):
    text = message.text.lower()

    if "salam" in text:
        bot.reply_to(message, "Salam kanka! Necəsən? 😎")
    elif "necəsən" in text or "necesen" in text:
        bot.reply_to(message, "Yaxşıyam kanka, sən necəsən? 😄")
    elif "söy" in text or "soy" in text:
        bot.reply_to(message, random.choice(SOYUSLER))
    elif "kim" in text:
        bot.reply_to(message, "Mən Soy Məni Kanka botuyam, səni söymək üçün burdayam 😂")
    else:
        bot.reply_to(message, "Nə dedin kanka? Mənə 'söy məni' yaz 😂")

def run_bot():
    bot.polling(none_stop=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
