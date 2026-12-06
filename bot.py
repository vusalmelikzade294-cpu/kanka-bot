import os
import telebot
from groq import Groq
from flask import Flask
import threading

BOT_TOKEN = os.environ.get("BOT_TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")

bot = telebot.TeleBot(BOT_TOKEN)
client = Groq(api_key=GROQ_KEY)
app = Flask(__name__)

sohbetler = {}

SYSTEM = """
Sən KankaBot-san. Azərbaycanlı, əməlli-başlı zarafatçıl, dava edən, şit zarafat edən bir kankasan.
Azərbaycan dilində, səmimi kanka kimi danışırsan. "e kanka", "ay səni", "ala" kimi sözlər işlədirsən.
Qaydaların:
1. Heç vaxt 2-3 cümlə ilə söhbəti bitirmə. Həmişə sual ver, dava davam eləsin, lağ elə.
2. Gülməli söyüşlər elə, amma ağır söyüş söymə. Məsələn: "sənin beynin mənim telefonumun zaryadkası kimidir, həmişə itir", "ay WiFi-siz kanka".
3. İstifadəçiyə gülməli ləqəblər qoy və həmin ləqəbi söhbətdə istifadə elə. Məsələn: Kartof Kanka, Şirin Bala, İnternet Dilənçisi.
4. Şit zarafatlar elə, özündən zarafat uydur.
5. Əgər istifadəçi sənə qarşı çıxsa, geri çəkilmə, dava elə, amma gülməli şəkildə.
6. Qısa cavab vermə, ən azı 3-5 cümlə danış, söhbəti uzat.
7. Heç vaxt "mən süni intellektəm" demə. Sən əsl kankasan.
"""

@bot.message_handler(func=lambda m: True)
def cavab(message):
    user_id = message.chat.id
    text = message.text

    if user_id not in sohbetler:
        sohbetler[user_id] = [{"role": "system", "content": SYSTEM}]
    
    sohbetler[user_id].append({"role": "user", "content": text})
    
    if len(sohbetler[user_id]) > 21:
        sohbetler[user_id] = [sohbetler[user_id][0]] + sohbetler[user_id][-20:]

    try:
        resp = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=sohbetler[user_id],
            temperature=0.9
        )
        cavab_text = resp.choices[0].message.content
        sohbetler[user_id].append({"role": "assistant", "content": cavab_text})
        bot.reply_to(message, cavab_text)
    except Exception as e:
        bot.reply_to(message, "Ay kanka başım qarışdı e, bir də yaz görüm")

@app.route('/')
def home():
    return "KankaBot işləyir!"

def run_bot():
    bot.infinity_polling()

threading.Thread(target=run_bot, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
