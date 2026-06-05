import os
import requests

WEBHOOK_URL = os.environ["DISCORD_WEBHOOK"]

# Meme API
meme = requests.get("https://meme-api.com/gimme/programmerhumor").json()

title = meme["title"]
image = meme["url"]

# Discord embed payload
payload = {
    "embeds": [
        {
            "title": title,
            "image": {"url": image}
        }
    ]
}

response = requests.post(WEBHOOK_URL, json=payload)

if response.status_code in [200, 204]:
    print("Meme sent successfully")
else:
    print("Error:", response.status_code, response.text)
