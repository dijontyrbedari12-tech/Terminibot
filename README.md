# TerminiBot

A small Telegram bot starter for driving-test appointment notifications.

## Current status
The Telegram bot can start and respond to `/start`, `/status`, and `/help`.
Automatic appointment detection is **not enabled yet**. The official Kosovo
appointment system's permitted availability endpoint and response format must
first be confirmed. This project does not scrape private accounts, store
e-Kosova passwords/cookies, or bypass access controls.

## Deploy on Render
1. Create a GitHub repository and add these files to its root.
2. In Render choose **New → Background Worker** and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `python main.py`
5. Add environment variable `BOT_TOKEN` with the token from BotFather.
6. Deploy, then open your Telegram bot and send `/start`.

Keep `BOT_TOKEN` secret. Never commit it to GitHub or send it in chat.

## Appointment monitoring
Do not set `SLOTS_API_URL` until the relevant authority confirms an official,
permitted public endpoint and its JSON format. Once confirmed, the polling
function in `main.py` can be completed to notify you about newly available slots.
