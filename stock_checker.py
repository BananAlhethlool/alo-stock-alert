import os
import urllib.request
import urllib.parse
import json

token = os.environ["TELEGRAM_BOT_TOKEN"]
chat_id = os.environ["TELEGRAM_CHAT_ID"]

url = f"https://api.telegram.org/bot{token}/sendMessage"

data = urllib.parse.urlencode({
    "chat_id": chat_id,
    "text": "🔔 نجح اختبار بوت مراقبة Alo Yoga!",
    "disable_notification": "false"
}).encode()

with urllib.request.urlopen(url, data=data) as response:
    result = json.load(response)
    print("Message sent:", result["ok"])
