import os
import json
import urllib.request
import urllib.parse

url = "https://www.aloyoga.com/ar-sa/products/u3031rg-accolade-crew-neck-pullover-warm-butter"

request = urllib.request.Request(
    url + ".js",
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=30) as response:
    product = json.load(response)

for variant in product["variants"]:
    if variant["title"] == "Warm Butter / XXS / Regular":
        if variant["available"] is True:
            token = os.environ["TELEGRAM_BOT_TOKEN"]
            chat_id = os.environ["TELEGRAM_CHAT_ID"]

            message = (
                "🚨 متوفر الآن!\n\n"
                "Accolade Crew Neck Pullover\n"
                "اللون: Warm Butter\n"
                "المقاس: XXS\n"
                "🏃‍♀️ الحقي عليه!\n\n"
                + url + "?variant=" + str(variant["id"])
            )

            data = urllib.parse.urlencode({
                "chat_id": chat_id,
                "text": message,
                "disable_notification": "false"
            }).encode()

            api = f"https://api.telegram.org/bot{token}/sendMessage"

            with urllib.request.urlopen(api, data=data, timeout=30) as response:
                result = json.load(response)
                print("Alert sent:", result["ok"])
        else:
            print("XXS is out of stock.")

        break
else:
    print("Requested variant not found.")
