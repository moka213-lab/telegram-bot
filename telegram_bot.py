"""
بوت تلغرام - اصول الدين
Professional Telegram Bot for Islamic Studies
المطور: [اسم المطور]
الإصدار: 2.0
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# إعدادات البوت
TOKEN = "8136633690:AAE6RdENQ_SoV1D5DlpiPqxtKFYU_KS2Nkc"

# تفعيل التسجيل للأخطاء
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# القائمة الرئيسية - سنوات دراسية فقط
MAIN_KEYBOARD = [
    [KeyboardButton("السنة الأولى")],
    [KeyboardButton("السنة الثانية")],
    [KeyboardButton("السنة الثالثة")],
    [KeyboardButton("السنة الرابعة")],
]

#_year_titles
YEAR_TITLES = {
    "year1": "السنة الأولى",
    "year2": "السنة الثانية",
    "year3": "السنة الثالثة",
    "year4": "السنة الرابعة"
}


def get_main_keyboard():
    """إنشاء القائمة الرئيسية"""
    return ReplyKeyboardMarkup(MAIN_KEYBOARD, resize_keyboard=True)


def get_year_keyboard(year_id: str) -> InlineKeyboardMarkup:
    """إنشاء لوحة اختيار السنة"""
    keyboard = [
        [InlineKeyboardButton("السنة الأولى", callback_data="year1")],
        [InlineKeyboardButton("السنة الثانية", callback_data="year2")],
        [InlineKeyboardButton("السنة الثالثة", callback_data="year3")],
        [InlineKeyboardButton("السنة الرابعة", callback_data="year4")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_not_available_keyboard() -> InlineKeyboardMarkup:
    """إنشاء لوحة غير متوفر"""
    keyboard = [
        [InlineKeyboardButton("رجوع", callback_data="back_main")]
    ]
    return InlineKeyboardMarkup(keyboard)


def format_welcome_message() -> str:
    """تنسيق رسالة الترحيب"""
    return (
        "╭━━━━━━━━━━━━━━━━━━━━━━╮\n"
        "┃   بوت اصول الدين     ┃\n"
        "┃      التعليمي        ┃\n"
        "╰━━━━━━━━━━━━━━━━━━━━━━╯\n\n"
        "▸ اختر السنة الدراسية\n"
        "▸ اضغط على أحد الخيارات أدناه"
    )


def format_not_available_message() -> str:
    """تنسيق رسالة غير متوفر"""
    return (
        "╭━━━━━━━━━━━━━━━━━━━━━━╮\n"
        "┃                     ┃\n"
        "┃   عذراً، غير متوفر ┃\n"
        "┃                     ┃\n"
        "┃  يرجى المحاولة      ┃\n"
        "┃  في وقت لاحق       ┃\n"
        "┃                     ┃\n"
        "╰━━━━━━━━━━━━━━━━━━━━━━╯"
    )


def format_year_message() -> str:
    """تنسيق رسالة اختيار السنة"""
    return "▸ اختر السنة الدراسية من القائمة"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """دالة البداية"""
    welcome_text = format_welcome_message()
    reply_markup = get_main_keyboard()
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالجة الرسائل"""
    text = update.message.text
    
    # التحقق من اختيار سنة
    if text in ["السنة الأولى", "السنة الثانية", "السنة الثالثة", "السنة الرابعة"]:
        year_text = format_year_message()
        reply_markup = get_year_keyboard(text)
        await update.message.reply_text(year_text, reply_markup=reply_markup)
    else:
        # رسالة غير مفهومة
        welcome_text = format_welcome_message()
        reply_markup = get_main_keyboard()
        await update.message.reply_text(welcome_text, reply_markup=reply_markup)


async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالجة الضغط على الأزرار"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == "back_main":
        # العودة للقائمة الرئيسية
        welcome_text = format_welcome_message()
        reply_markup = get_main_keyboard()
        await query.edit_message_text(welcome_text, reply_markup=reply_markup)
    elif data.startswith("year"):
        # عرض رسالة غير متوفر
        not_available_text = format_not_available_message()
        reply_markup = get_not_available_keyboard()
        await query.edit_message_text(not_available_text, reply_markup=reply_markup)


def main():
    """الدالة الرئيسية"""
    application = Application.builder().token(TOKEN).build()
    
    # إضافة المعالجات
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    application.add_handler(CallbackQueryHandler(handle_callback))
    
    # تشغيل البوت
    application.run_polling()


if __name__ == "__main__":
    main()
