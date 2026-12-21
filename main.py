import os
import sys

import requests

FEED = "https://meme-api.com/gimme/programmerhumor"
TIMEOUT_SECONDS = 15


def fail(message):
    print(message, file=sys.stderr)
    raise SystemExit(1)


def main():
    webhook = os.getenv("DISCORD_WEBHOOK")
    if not webhook:
        fail("Set DISCORD_WEBHOOK before running the bot.")

    try:
        feed = requests.get(FEED, timeout=TIMEOUT_SECONDS)
    except requests.RequestException:
        fail("Could not reach the Meme API.")
    if feed.status_code != 200:
        fail(f"Meme API returned HTTP {feed.status_code}.")

    try:
        meme = feed.json()
        title, image = meme["title"], meme["url"]
    except (ValueError, KeyError, TypeError):
        fail("Invalid Meme API response.")
    if not all(isinstance(value, str) and value.strip() for value in (title, image)):
        fail("Expected a meme title and image URL.")

    payload = {"embeds": [{"title": title, "image": {"url": image}}]}
    try:
        response = requests.post(
            webhook, json=payload, timeout=TIMEOUT_SECONDS, allow_redirects=False
        )
    except requests.RequestException:
        # The exception can contain the webhook URL, including its secret.
        fail("Could not confirm delivery to Discord.")
    if response.status_code not in (200, 204):
        fail(f"Discord returned HTTP {response.status_code}.")
    print("Meme sent successfully")


if __name__ == "__main__":
    main()
