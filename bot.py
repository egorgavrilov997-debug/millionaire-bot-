
import sqlite3
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

import os

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("9091125182:AAHKnochRoz3uDyjgRCRodOxp4cUYkWM5N8" ) 

db = sqlite3.connect("millionaire.db")
db.execute("""
CREATE TABLE IF NOT EXISTS players (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    balance INTEGER DEFAULT 10000
)
""")
db.commit()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    db.execute(
        "INSERT OR IGNORE INTO players (user_id, username) VALUES (?, ?)",
        (user.id, user.first_name)
    )
    db.commit()

    cursor = db.execute(
        "SELECT balance FROM players WHERE user_id = ?",
        (user.id,)
    )
    balance = cursor.fetchone()[0]

    await update.message.reply_text(
        f"💰 Добро пожаловать в MILLIONAIRE!\n\n"
        f"Твой стартовый капитал: ${balance:,}\n"
        f"Удачи в бизнесе!"
    )

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    cursor = db.execute(
        "SELECT balance FROM players WHERE user_id = ?",
        (user_id,)
    )
    player = cursor.fetchone()

    if player:
        await update.message.reply_text(
            f"💰 Твой баланс: ${player[0]:,}"
        )
    else:
        await update.message.reply_text(
            "Сначала напиши /start"
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("profile", profile))
    print("MILLIONAIRE запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
