import telebot
import requests
import json
from telebot import types

# 🔑 Ключи
TELEGRAM_TOKEN = "8441771607:AAHm_wC0a6zx-bmzn-NAdcHQ3bqpkKRijQQ"
GEMINI_API_KEY = "AIzaSyCpbehyKLdP1vMZrvaKfq51YtIfl6ysDMQ"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 🤖 Запрос к Gemini
def ask_ai(prompt):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": GEMINI_API_KEY
    }
    data = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return f"⚠️ Ошибка запроса: {e}"

# 🪄 Приветственное меню
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🧾 О нас")
    btn2 = types.KeyboardButton("📞 Контакты")
    btn3 = types.KeyboardButton("🌐 Соцсети")
    btn4 = types.KeyboardButton("🤖 ИИ чат")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)

    bot.send_message(
        message.chat.id,
        "👋 Привет! Добро пожаловать в нашего ИИ-бота.\n"
        "👇 Выберите нужный пункт в меню:",
        reply_markup=markup
    )

# 📨 Обработка кнопок и сообщений
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_text = message.text

    if user_text == "🧾 О нас":
        bot.send_message(
            message.chat.id,
            "🎓 Я студент, создаю и обучаю ИИ-ботов.\n"
            "🤖 Этот бот использует Google Gemini."
        )

    elif user_text == "📞 Контакты":
        bot.send_message(
            message.chat.id,
            "📞 Телефон: 555998819\n"
            "📬 Telegram: @ezii_x_good"
        )

    elif user_text == "🌐 Соцсети":
        bot.send_message(
            message.chat.id,
            "📲 Наши соцсети:\n"
            "• Instagram: [instagram.com/ezii_x_good](https://instagram.com/ezii_x_good)\n"
            "• Telegram: [t.me/ezii_x_good](https://t.me/ezii_x_good)\n"
            "• TikTok: [tiktok.com/@ezii_x_good](https://tiktok.com/@ezii_x_good)",
            parse_mode="Markdown"
        )

    elif user_text == "🤖 ИИ чат":
        bot.send_message(
            message.chat.id,
            "💬 Можешь задавать мне любые вопросы.\n"
            "🧠 Я отвечу с помощью Google Gemini."
        )

    else:
        # Если пользователь пишет текст — отвечаем через ИИ
        bot.send_chat_action(message.chat.id, 'typing')
        answer = ask_ai(user_text)
        bot.reply_to(message, answer)

print("🚀 Бот запущен с меню: О нас / Контакты / Соцсети / ИИ чат ...")
bot.infinity_polling()
