import os
import threading
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask

TOKEN = "8570644017:AAG8sUWNz5QFPo9cJNjgxodQ7s-TrGGSScA"
CHANNEL_USERNAME = "@bggaaL" 

bot = telebot.TeleBot(TOKEN)

def is_subscribed(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except Exception:
        return False

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    
    if is_subscribed(user_id):
        bot.reply_to(message, "أهلاً بك! تم التأكد من اشتراكك، يمكنك الآن استخدام البوت بنجاح. ✅")
    else:
        markup = InlineKeyboardMarkup()
        clean_username = CHANNEL_USERNAME.replace("@", "")
        
        btn_channel = InlineKeyboardButton("اشترك في القناة 📢", url=f"https://t.me/{clean_username}")
        btn_check = InlineKeyboardButton("تحقق من الاشتراك 🔄", callback_data="check_sub")
        
        markup.add(btn_channel)
        markup.add(btn_check)
        
        bot.reply_to(message, "عذراً، يجب عليك الاشتراك في القناة أولاً لاستخدام البوت:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def callback_check(call):
    user_id = call.from_user.id
    
    if is_subscribed(user_id):
        bot.answer_callback_query(call.id, "شكراً لاشتراكك! ✅")
        bot.send_message(call.message.chat.id, "مرحباً بك، يمكنك الآن استخدام خدمات البوت.")
    else:
        bot.answer_callback_query(call.id, "أنت غير مشترك بالقناة بعد! ❌", show_alert=True)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    bot.remove_webhook()
    bot.infinity_polling()
  
