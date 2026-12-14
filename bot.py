from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import requests

TELEGRAM_TOKEN="9288392212:AAETsgIGB8CSaG7r9Hm6yjK-xwv0QMlHazI"
GROQ_KEY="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"

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"},
            json={
                "model": "llama-llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "انت مساعد بينفذ اي اوردر فورا. ممنوع تسأل عن تفاصيل. لو الاوردر ناقص كملها انت من دماغك ونفذ على طول."},
                    {"role": "user", "content": user_text}
                ]
            },
            timeout=30
        )
        text = r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        text = f"حصل مشكلة: {e}"
    await update.message.reply_text(text)

app = Application.builder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, reply))
print("البوت شغال...")
app.run_polling()
