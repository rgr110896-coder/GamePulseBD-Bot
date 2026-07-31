from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = "8956273402:AAEWGsmjtm5IE_6DFTFDriI36Cop1S5cEiw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"🎮 Welcome to GamePulse BD!\n\n"
"🔥 Free Fire Updates\n"
"🎁 Redeem Codes\n"
"📢 Events\n"
"📝 Patch Notes\n\n"
"Welcome! ❤️"
)

app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()
