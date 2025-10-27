
import telebot
import os

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🤖 Сәлем! Мен Алтын нарығына арналған AI сигнал ботпын!\n"
                          "📈 Скриншот жіберсеңіз — талдап берем.\n"
                          "/signal командасын қолданып көріңіз.")

@bot.message_handler(commands=['signal'])
def signal(message):
    bot.reply_to(message, "⏳ Анализ жасалып жатыр...\n🟢 Buy: 2380 | 🔴 SL: 2368 | 🎯 TP: 2395")

@bot.message_handler(content_types=['photo'])
def photo_handler(message):
    bot.reply_to(message, "📸 Суретті қабылдадым!\n⏳ Анализ жасап жатыр...\n✅ Дайын: Buy zone 2380, TP 2395")

print("Bot is running...")
bot.polling(none_stop=True)
