import os

from dotenv import load_dotenv

from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    CallbackQueryHandler,
    filters
)

from telegram import InlineKeyboardMarkup, InlineKeyboardButton

from transcript import get_transcript
from openrouter_client import generate_summary, generate_answer


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")


# store transcript per user
user_sessions = {}

# store language per user
user_language = {}


# START COMMAND
async def start(update, context):

    keyboard = [
        [
            InlineKeyboardButton("English", callback_data="lang_en"),
            InlineKeyboardButton("हिन्दी", callback_data="lang_hi")
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Please select language / कृपया भाषा चुनें:",
        reply_markup=reply_markup
    )


# LANGUAGE SELECTION
async def language_selection(update, context):

    query = update.callback_query

    await query.answer()

    chat_id = query.message.chat_id

    if query.data == "lang_hi":

        user_language[chat_id] = "hi"

        await query.message.reply_text(
            "भाषा हिंदी सेट हो गई है। अब YouTube लिंक भेजें।"
        )

    else:

        user_language[chat_id] = "en"

        await query.message.reply_text(
            "Language set to English. Now send YouTube link."
        )


# HELP COMMAND
async def help_command(update, context):

    await update.message.reply_text(
        "/start → Select language\n"
        "Send YouTube link → Get summary\n"
        "Ask questions → Get answers\n"
    )


# HANDLE LONG MESSAGE SAFELY
async def send_long_message(update, text):

    MAX_LENGTH = 4000

    for i in range(0, len(text), MAX_LENGTH):

        await update.message.reply_text(text[i:i+MAX_LENGTH])


# HANDLE MESSAGES
async def handle_message(update, context):

    chat_id = update.message.chat_id

    original_message = update.message.text.strip()

    message_lower = original_message.lower()

    language = user_language.get(chat_id)


    # language not selected
    if not language:

        await update.message.reply_text(
            "Please select language first using /start"
        )

        return


    # CASE 1: YouTube link
    if "youtube.com/watch" in message_lower or "youtu.be/" in message_lower:


        # show fetching message
        if language == "hi":

            processing_msg = await update.message.reply_text(
                "Transcript प्राप्त किया जा रहा है..."
            )

        else:

            processing_msg = await update.message.reply_text(
                "Fetching transcript..."
            )


        title, transcript, error = get_transcript(original_message)


        if error:

            await processing_msg.delete()

            await update.message.reply_text(error)

            return


        user_sessions[chat_id] = {
            "title": title,
            "transcript": transcript
        }


        # show summary processing
        if language == "hi":

            await processing_msg.edit_text(
                "Summary बनाया जा रहा है..."
            )

        else:

            await processing_msg.edit_text(
                "Generating summary..."
            )


        summary = generate_summary(title, transcript, language)

        summary = summary.replace("```", "").replace("**", "").strip()


        # DELETE processing message to prevent timeout
        await processing_msg.delete()


        # SEND summary safely
        await send_long_message(update, summary)


        # notify user
        if language == "hi":

            await update.message.reply_text(
                "अब आप इस वीडियो से प्रश्न पूछ सकते हैं।"
            )

        else:

            await update.message.reply_text(
                "You can now ask questions about this video."
            )


    # CASE 2: invalid link
    elif message_lower.startswith("http://") or message_lower.startswith("https://"):

        if language == "hi":

            await update.message.reply_text(
                "अमान्य लिंक। कृपया सही YouTube लिंक भेजें।"
            )

        else:

            await update.message.reply_text(
                "Invalid link. Please send valid YouTube link."
            )


    # CASE 3: question without transcript
    elif chat_id not in user_sessions:

        if language == "hi":

            await update.message.reply_text(
                "पहले YouTube लिंक भेजें।"
            )

        else:

            await update.message.reply_text(
                "Please send YouTube link first."
            )


    # CASE 4: answer question
    else:

        transcript = user_sessions[chat_id]["transcript"]


        # show processing message
        if language == "hi":

            processing_msg = await update.message.reply_text(
                "उत्तर खोजा जा रहा है..."
            )

        else:

            processing_msg = await update.message.reply_text(
                "Finding answer..."
            )


        answer = generate_answer(original_message, transcript, language)

        answer = answer.replace("```", "").strip()


        # DELETE processing message to prevent timeout
        await processing_msg.delete()


        # SEND answer safely
        await send_long_message(update, answer)


# MAIN
def main():

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(CommandHandler("help", help_command))

    app.add_handler(CallbackQueryHandler(language_selection))

    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    print("Bot running successfully with Hindi and English support...")

    app.run_polling()


if __name__ == "__main__":

    main()