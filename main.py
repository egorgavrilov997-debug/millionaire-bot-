
import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text):
    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": text
    }).encode()

    urllib.request.urlopen(API + "sendMessage", data=data)

def main():
    offset = 0

    print("MILLIONAIRE запущен!")

    while True:
        try:
            url = API + "getUpdates?timeout=30&offset=" + str(offset)
            with urllib.request.urlopen(url, timeout=35) as response:
                updates = json.loads(response.read())

            for update in updates["result"]:
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat = message.get("chat", {})
                chat_id = chat.get("id")
                text = message.get("text", "")

                if not chat_id:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "💎 Добро пожаловать в MILLIONAIRE!\n\n"
                        "Твой стартовый капитал: $10 000\n\n"
                        "Команды:\n"
                        "/profile — мой профиль\n"
                        "/work — работать\n"
                        "/business — бизнес\n"
                        "/top — рейтинг игроков"
                    )
                elif text == "/profile":
                    send_message(chat_id, "👤 Твой профиль MILLIONAIRE скоро появится!")
                elif text == "/work":
                    send_message(chat_id, "💼 Система работы скоро появится!")
                elif text == "/business":
                    send_message(chat_id, "🏢 Магазин бизнеса скоро появится!")
                elif text == "/top":
                    send_message(chat_id, "🏆 Рейтинг игроков скоро появится!")

        except Exception as error:
            print("Ошибка:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
