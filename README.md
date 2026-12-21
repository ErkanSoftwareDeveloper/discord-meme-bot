# Discord Meme Bot

A Python script that posts one programming meme to a Discord channel per run.
[GitHub Actions](.github/workflows/run.yml) schedules it for 09:00 UTC on Mondays, Wednesdays and Fridays.

## Set up the bot

1. Fork this repository and enable Actions in your fork.
2. In Discord, open the destination channel’s settings and create a webhook under **Integrations → Webhooks**.
3. In your fork, open **Settings → Secrets and variables → Actions**. Create a repository secret named `DISCORD_WEBHOOK` and paste in the webhook URL.
4. Open **Actions → Meme Bot Scheduler → Run workflow** to send a real post to the channel.

Keep the URL private. If it leaks, delete the webhook in Discord and replace the secret with a new webhook URL.

## How it works

[main.py](main.py) fetches a post from the Meme API’s `programmerhumor` feed, then sends its title and image to Discord as an embed. The job exits after that single request to Discord.

To change the schedule, edit the cron expression in [run.yml](.github/workflows/run.yml).

![Example of a meme posted in Discord](https://github.com/user-attachments/assets/f2cd1755-1bd7-4098-933a-3a0c1b040cfd)

## License

MIT License
