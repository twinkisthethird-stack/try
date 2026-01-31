from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = "8598542522:AAEVVW9zol1Yo41CfmTz3oxQ2E3LsOUDsZI"
balance = 0
awaiting_amount = False

def get_keyboard():
    """Возвращает клавиатуру с кнопками"""
    keyboard = [
        [InlineKeyboardButton("Потратить", callback_data="spend")],
        [InlineKeyboardButton("Показать баланс", callback_data="show")],
        [InlineKeyboardButton("Сбросить баланс", callback_data="reset")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Бот запущен! Вот твои кнопки:", 
        reply_markup=get_keyboard()
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global balance, awaiting_amount
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "show":
        await query.message.reply_text(f"Твой баланс: {balance} руб.", reply_markup=get_keyboard())
    elif data == "spend":
        awaiting_amount = True
        await query.message.reply_text("Введите сумму, которую хотите потратить (можно в минус):", reply_markup=get_keyboard())
    elif data == "reset":
        balance = 200
        await query.message.reply_text(f"Баланс сброшен. Теперь у тебя {balance} руб.", reply_markup=get_keyboard())

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global balance, awaiting_amount
    if awaiting_amount:
        text = update.message.text
        if text.isdigit() or (text.startswith("-") and text[1:].isdigit()):
            amount = int(text)
            balance -= amount
            await update.message.reply_text(f"Вы потратили {amount} руб. Текущий баланс: {balance} руб.", reply_markup=get_keyboard())
        else:
            await update.message.reply_text("Неверный ввод! Введите число.", reply_markup=get_keyboard())
        awaiting_amount = False
    else:
        await update.message.reply_text("Нажмите кнопку, чтобы действовать с балансом.", reply_markup=get_keyboard())

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Бот запущен! Напишите /start в Telegram, чтобы проверить кнопки.")
    app.run_polling()
