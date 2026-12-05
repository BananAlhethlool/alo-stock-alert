import os
import json
import urllib.request

token = os.environ["TELEGRAM_BOT_TOKEN"]
api = f"https://api.telegram.org/bot{token}"

with urllib.request.urlopen(api + "/getMe") as response:
    data = json.load(response)

if data.get("ok"):
    print("Telegram bot connected successfully")
else:
    raise RuntimeError("Telegram connection failed")
