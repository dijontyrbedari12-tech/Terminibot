import os
import logging
import asyncio
from datetime import datetime, timezone

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
log = logging.getLogger("terminibot")

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHECK_INTERVAL_SECONDS = int(os.getenv("CHECK_INTERVAL_SECONDS", "300"))
SLOTS_API_URL = os.getenv("SLOTS_API_URL", "").strip()

# IMPORTANT:
# SLOTS_API_URL must be an officially supported, publicly accessible endpoint
# that returns JSON. Do not put e-Kosova passwords, cookies, or private tokens here.
# Expected example JSON: {"slots":[{"date":"2026-12-28","time":"09:00"}]}
# The official booking system's supported availability source has NOT yet been
# verified, so monitoring is intentionally disabled until that source is confirmed.

last_seen = set()
monitoring_ready = bool(SLOTS_API_URL)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "TerminiBot është aktiv.\\n"
        "Do të të njoftoj kur të konfigurohet një burim zyrtar i disponueshmërisë.\\n"
        "Për momentin kontrollimi automatik i termineve është i çaktivizuar."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = "i konfiguruar" if monitoring_ready else "nuk është konfiguruar"
    await update.message.reply_text(
        f"TerminiBot: aktiv\\n"
        f"Kontrollimi i termineve: {state}\\n"
        f"Intervali i synuar: çdo {CHECK_INTERVAL_SECONDS // 60} minuta."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start – aktivizo bisedën me botin\\n"
        "/status – shiko gjendjen\\n"
        "/help – ndihmë"
    )


async def check_slots(context: ContextTypes.DEFAULT_TYPE):
    # No guessed URL, browser automation, login scraping, or bypassing access controls.
    # Implement only after the official authority confirms an allowed availability API.
    if not SLOTS_API_URL:
        return
    log.warning("SLOTS_API_URL is set, but an official response parser must be verified before use.")


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))
    if app.job_queue:
        app.job_queue.run_repeating(
            check_slots,
            interval=CHECK_INTERVAL_SECONDS,
            first=15,
        )
    app.run_polling()


if __name__ == "__main__":
    main()
