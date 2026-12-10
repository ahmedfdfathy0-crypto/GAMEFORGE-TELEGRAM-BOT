
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً بك في GAMEFORGE AI BOT! 🚀\n\n"
        "أنا مساعدك لإنشاء التطبيقات والألعاب.\n"
        "قريباً هتقدر تطلب مني إنشاء مشروعك من هنا."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "اكتب /start لبدء استخدام GAMEFORGE AI BOT."
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("GAMEFORGE AI BOT is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
