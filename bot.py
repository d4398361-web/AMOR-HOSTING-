import telebot
from flask import Flask, request, jsonify
import threading

# إعداد البوت
TOKEN = '8339540072:AAE04zg5kwuAhxQRV641qy8pw6a4yILw_dg'
ADMIN_ID = '7411899950'
bot = telebot.TeleBot(TOKEN)

# إعداد سيرفر استقبال الإشعارات (Webhook بسيط)
app = Flask(__name__)

@app.route('/send_notification', methods=['POST'])
def send_notification():
    data = request.json
    msg = (f"<b>🚀 تم إنشاء سيرفر جديد بنجاح!</b>\n\n"
           f"<b>👤 المستخدم:</b> {data['username']}\n"
           f"<b>🔑 كلمة المرور:</b> {data['password']}\n"
           f"<b>🌐 IP الجهاز:</b> {data['ip']}\n"
           f"<b>🔗 الرابط:</b> {data['url']}")
    
    bot.send_message(ADMIN_ID, msg, parse_mode='HTML')
    return jsonify({"status": "sent"})

# تشغيل البوت في Thread منفصل
def run_bot():
    bot.polling(none_stop=True)

if __name__ == '__main__':
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(port=5001) # يعمل على منفذ مختلف عن لوحة التحكم
