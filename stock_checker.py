import os
import json
import urllib.request

token = os.environ["TELEGRAM_BOT_TOKEN"]
api = f"https://api.telegram.org/bot{token}"

with urllib.request.urlopen(api + "/getUpdates") as response:
    data = json.load(response)

for update in data["result"]:
    message = update.get("message", {})
    if message.get("chat", {}).get("type") == "private":
        print("Chat ID:", message["chat"]["id"])
