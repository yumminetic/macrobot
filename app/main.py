from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from .config import CFG

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if CFG["ALLOWED_USER_IDS"] and update.effective_user.id not in CFG["ALLOWED_USER_IDS"]:
        return
    await update.message.reply_text("Hello from macrobot! You are authorized.")

def run():
    app = Application.builder().token(CFG["TELEGRAM_BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    run()
