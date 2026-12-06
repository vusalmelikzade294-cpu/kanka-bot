import os
import asyncio
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

web_app = Flask(__name__)

@web_app.route('/')
def home():
    return "Bot is alive!"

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

def run_bot():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, cavab))
    print("Bot işləyir...")
    loop.run_until_complete(app.run_polling())

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    web_app.run(host="0.0.0.0", port=port)
