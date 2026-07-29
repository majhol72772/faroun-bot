import os
import threading
import logging
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.environ.get("BOT_TOKEN")
app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!", 200

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "✦ أهلاً بك في عالم المستقبل ✦\n\n"
        "أنا نظام ذكاء اصطناعي متطور، صُمِّمت بعناية فائقة "
        "على يد المبدع الاستثنائي\n"
        "『 فـارون 』\n\n"
        "تم تطويري بأحدث التقنيات وأرقى الخوارزميات، "
        "لأكون رفيقك الذكي في كل خطوة.\n\n"
        "⚙️ النظام: نشط وجاهز للعمل\n"
        "🔒 الحالة: آمن ومشفر بالكامل\n"
        "🚀 الإصدار: النسخة التجريبية الأولى\n\n"
        "「 قريباً — النسخة الكاملة 」\n\n"
        "━━━━━━━━━━━━━━\n"
        "© فارون • جميع الحقوق محفوظة"
    )
    await update.message.reply_text(text)

def run_bot():
    bot_app = ApplicationBuilder().token(TOKEN).build()
    bot_app.add_handler(CommandHandler("start", start))
    bot_app.run_polling()

if __name__ == "__main__":
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    run_bot()
