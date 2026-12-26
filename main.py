import os
import logging
from datetime import time
from zoneinfo import ZoneInfo
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@pouyaporlasmi"

logging.basicConfig(level=logging.INFO)

POSTS = [
    "🌿 صبح بخیر مازندران؛ سرزمین زیبایی‌ها",
    "🌊 دریای خزر، نگین شمال ایران",
    "❤️ شما اهل کدام شهر مازندران هستید؟",
    "🌲 طبیعت مازندران را پاکیزه نگه داریم.",
]

async def publish(context: ContextTypes.DEFAULT_TYPE):
    post = POSTS.pop(0)
    POSTS.append(post)
    await context.bot.send_message(
        chat_id=CHANNEL,
        text=post
    )
    logging.info("Post published successfully")

async def start(update, context):
    await update.message.reply_text(
        "سلام! ربات مازندران ۲۰۲۲ آماده است 🌿"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

for hour in [9, 12, 15, 18, 21, 23]:
    app.job_queue.run_daily(
        publish,
        time=time(hour, 0, tzinfo=ZoneInfo("Asia/Tehran"))
    )

app.run_polling()
