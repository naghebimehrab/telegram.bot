from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8558064424:AAGy4rBCBlL8ww5rTR28OY_yOudqfng0KUw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ربات با موفقیت روشن شد 🚀")

app = ApplicationBuilder().token("TOKEN_HERE").build()

app.add_handler(CommandHandler("start", start))

app.run_polling()