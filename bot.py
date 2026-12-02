import os
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN", "ضع_توكن_البوت_هنا_من_BotFather")

PAIRS = ["XAU/USD", "EUR/USD", "GBP/USD"]
TIMEFRAMES = ["1m", "5m", "15m"]


def main_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton(f"📊 {pair}", callback_data=f"pair:{pair}") for pair in PAIRS],
        [InlineKeyboardButton("🔗 الروابط", callback_data="links")],
    ]
    return InlineKeyboardMarkup(keyboard)


def timeframe_keyboard(pair: str) -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton(tf, callback_data=f"tf:{pair}:{tf}")
            for tf in TIMEFRAMES
        ],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="back_main")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "أهلاً بك في بوت إشارات وحركة السعر.\n"
        "اختر الزوج لبدء الفحص:"
    )
    await update.message.reply_text(text, reply_markup=main_menu_keyboard())


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "back_main":
        await query.edit_message_text(
            "اختر الزوج لبدء الفحص:",
            reply_markup=main_menu_keyboard(),
        )

    elif data.startswith("pair:"):
        pair = data.split(":", 1)[1]
        await query.edit_message_text(
            f"الزوج المختار: *{pair}*\nاختر الفريم الزمني:",
            parse_mode="Markdown",
            reply_markup=timeframe_keyboard(pair),
        )

    elif data.startswith("tf:"):
        _, pair, tf = data.split(":", 2)
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

        # هنا تربط دالة جلب السعر الحقيقي أو حساب المؤشر بدلاً من النص التجريبي
        signal_text = (
            f"📌 *تقرير حركة السعر*\n"
            f"• الزوج: `{pair}`\n"
            f"• الفريم: `{tf}`\n"
            f"• الحالة: مراقبة مستوى السعر الحالي\n"
            f"• الوقت: `{now_str}`\n\n"
            f"_تنبيه: أداة متابعة وتحليل، راجع شارتك قبل أي قرار._"
        )
        await query.edit_message_text(
            signal_text,
            parse_mode="Markdown",
            reply_markup=timeframe_keyboard(pair),
        )

    elif data == "links":
        links_kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ رجوع", callback_data="back_main")]
        ])
        await query.edit_message_text(
            "🔗 *الروابط المعتمدة*\nأضف روابطك هنا عند التعديل.",
            parse_mode="Markdown",
            reply_markup=links_kb,
        )


def main() -> None:
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
