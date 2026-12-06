import os
import threading
from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is alive!"
def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
threading.Thread(target=run_web, daemon=True).start()
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "9105087953:AAEfFTpFrNnEMGbQD67C3ZPRZV7oZWXz03U"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ayə kanka, mən gəldim 😎 Nə var nə yox? Yaz görüm, söhbət edək.")

async def cavab(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "salam" in text:
        await update.message.reply_text("Aleykum salam kanka, xoş gəldin! Necəsən?")
    elif "necəsən" in text or "necesen" in text:
        await update.message.reply_text("Yaxşıyam kanka, sən necəsən? Sən yazanda keyfim açılır.")
    elif "kim" in text:
        await update.message.reply_text("Mən sənin kanka botunam, Vüsal düzəltdi məni.")
    else:
        await update.message.reply_text(f"Dediyini eşitdim kanka: {update.message.text} 😄 Davam elə, qulaq asıram.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, cavab))
    print("Bot işləyir...")
    app.run_polling()

if __name__ == "__main__":
    main()
