import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

# روابط التطبيقات
app_links = {
    "WOWBET": "https://refpa0320.com/L?tag=d_4666251m_110737c_&site=4666251&ad=110737",
    "PariPulse": "https://pari-pulse.com/Bmax-app",
    "XPariBet": "https://xp-aff.com/L?tag=d_4587959m_71587c_apk1&site=4587959&ad=71587"
}

# روابط السكربتات
scripts = {
    "سكربت التفاحة": "https://t.me/Max380_Egypt/1434",
    "سكربت الطيّارة": "https://t.me/Max380_Egypt/1356",
    "سكربت الجواهر": "https://t.me/Max380_Egypt/1434"
}

# روابط التواصل
social_links = [
    ("قناة التليجرام", "https://t.me/Max380_Egypt"),
    ("جروب VIP", "https://t.me/+bON39_aEXk8wMmI0"),
    ("يوتيوب", "https://youtube.com/@max380_egypt1?si=BaDaPGSE9yQFxTsM"),
    ("فيسبوك", "https://www.facebook.com/profile.php?id=100078460972702"),
    ("تواصل مباشر", "https://t.me/MaxBet_Egypt")
]

promo_code = "MAX380"

# الرسالة الرئيسية
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(app, callback_data=app)] for app in app_links.keys()]
    keyboard.append([InlineKeyboardButton("📣 روابطنا", callback_data="روابطنا")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("اختر التطبيق:", reply_markup=reply_markup)

# التعامل مع الأزرار
async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data in app_links:
        keyboard = [
            [InlineKeyboardButton("📥 تحميل التطبيق", url=app_links[data])],
            [InlineKeyboardButton("📋 البروموكود", callback_data=f"بروموكود:{data}")],
            [InlineKeyboardButton("💳 200", callback_data=f"ايداع:{data}:200"),
             InlineKeyboardButton("💳 350", callback_data=f"ايداع:{data}:350"),
             InlineKeyboardButton("💳 500", callback_data=f"ايداع:{data}:500")],
            [InlineKeyboardButton("🎯 السكربتات", callback_data=f"سكربتات:{data}")],
            [InlineKeyboardButton("⬅️ رجوع", callback_data="رجوع")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        text = f"تفاصيل {data}:\nالبروموكود: {promo_code}\nالحد الأدنى للإيداع: يختلف حسب المبلغ"
        await query.edit_message_text(text, reply_markup=reply_markup)

    elif data.startswith("بروموكود:"):
        await query.answer(f"البروموكود الخاص بك: {promo_code}", show_alert=True)

    elif data.startswith("ايداع:"):
        _, app_name, amount = data.split(":")
        await query.answer(f"لإيداع {amount} ج، استخدم البروموكود {promo_code}", show_alert=True)

    elif data.startswith("سكربتات:"):
        _, app_name = data.split(":")
        keyboard = [[InlineKeyboardButton(name, url=link)] for name, link in scripts.items()]
        keyboard.append([InlineKeyboardButton("⬅️ رجوع", callback_data=app_name)])
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"السكربتات المتاحة لـ {app_name}:", reply_markup=reply_markup)

    elif data == "روابطنا":
        keyboard = [[InlineKeyboardButton(name, url=link)] for name, link in social_links]
        keyboard.append([InlineKeyboardButton("⬅️ رجوع", callback_data="رجوع")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("روابطنا الرسمية:", reply_markup=reply_markup)

    elif data == "رجوع":
        keyboard = [[InlineKeyboardButton(app, callback_data=app)] for app in app_links.keys()]
        keyboard.append([InlineKeyboardButton("📣 روابطنا", callback_data="روابطنا")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("اختر التطبيق:", reply_markup=reply_markup)

# تشغيل البوت
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
