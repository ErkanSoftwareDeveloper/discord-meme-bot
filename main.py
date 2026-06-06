import os
import requests

WEBHOOK_URL = os.environ["https://discord.com/api/webhooks/1512854499306504273/dQ4AgHhwRQmWzg00e0My0rKQHT_LM7SVCa0ryvVKDXTpyF0ms8Nf1k-JzWcYgRtUxBDU"]
meme = requests.get("https://meme-api.com/gimme/programmerhumor").json()

title = meme["title"]
image = meme["url"]

payload = {
    "embeds": [
        {
            "title": title,
            "image": {"url": image}
        }
    ]
}

response = requests.post(WEBHOOK_URL, json=payload)

print(f"Discord status: {response.status_code}")
