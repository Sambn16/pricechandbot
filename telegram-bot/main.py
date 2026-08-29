from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
from handler import get_prices
from database import add_user, init_db
from assets import text
from handler import get_prices
from dotenv import load_dotenv, find_dotenv
import os


async def post_init(application: Application):
    await init_db()
    print("Database created!")
    
load_dotenv(find_dotenv())

TOKEN = os.getenv("TELEGRAM_TOKEN")
app = Application.builder().token(TOKEN).post_init(post_init).build()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await add_user(update.message.from_user.id)
    await update.message.reply_text(text["start"], parse_mode=ParseMode.MARKDOWN)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(text["help"])


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(get_prices(), parse_mode=ParseMode.MARKDOWN)




app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler(["price", "chand", "gheymat"], on_message))
app.add_handler(MessageHandler(filters.Regex(r"^(قیمت|نرخ|چند|چنده|ارز)\s*[?؟]*$"), on_message))
print('BOT STARTED')
app.run_polling()