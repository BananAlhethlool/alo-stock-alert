import urllib.request
import json

url = "https://www.aloyoga.com/ar-sa/products/u3031rg-accolade-crew-neck-pullover-warm-butter.js"

request = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=30) as response:
    product = json.load(response)

print("Product:", product.get("title"))

for variant in product.get("variants", []):
    print(
        variant.get("title"),
        "Available:", variant.get("available")
    )
