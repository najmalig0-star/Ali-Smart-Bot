import osimport os
import logging
from telegram import Update
from telegram.ext import (
    Application,
        CommandHandler,
            MessageHandler,
                ContextTypes,
                    filters
                    )
                    from openai import AsyncOpenAI

                    # إعداد السجلات
                    logging.basicConfig(
                        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                            level=logging.INFO
                            )

                            # قراءة المفاتيح من Secrets
                            BOT_TOKEN = os.getenv("BOT_TOKEN")
                            OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

                            client = AsyncOpenAI(api_key=OPENAI_API_KEY)


                            # أمر البداية
                            async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
                                await update.message.reply_text(
                                        "👋 مرحباً بك في Ali Smart Assistant\n\n"
                                                "🤖 أنا مساعدك الذكي.\n"
                                                        "أستطيع الإجابة عن أسئلتك ومساعدتك في مختلف المجالات.\n\n"
                                                                "🌐 أدعم اللغة العربية والإنجليزية.\n\n"
                                                                        "✍️ أرسل سؤالك الآن!"
                                                                            )


                                                                            # أمر المساعدة
                                                                            async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
                                                                                await update.message.reply_text(
                                                                                        "📚 كيفية استخدام البوت:\n\n"
                                                                                                "1- أرسل أي سؤال.\n"
                                                                                                        "2- سأقوم بتحليله والإجابة عنه.\n"
                                                                                                                "3- يمكنك التحدث بالعربية أو الإنجليزية.\n\n"
                                                                                                                        "🤖 Ali Smart Assistant"
                                                                                                                            )


                                                                                                                            # استقبال الرسائل والإجابة بالذكاء الاصطناعي
                                                                                                                            async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):

                                                                                                                                user_message = update.message.text

                                                                                                                                    await update.message.chat.send_action("typing")

                                                                                                                                        try:
                                                                                                                                                response = await client.responses.create(
                                                                                                                                                            model="gpt-5.5",
                                                                                                                                                                        instructions=(
                                                                                                                                                                                        "You are Ali Smart Assistant. "
                                                                                                                                                                                                        "You are a helpful intelligent assistant. "
                                                                                                                                                                                                                        "Answer in the same language used by the user. "
                                                                                                                                                                                                                                        "Support Arabic and English. "
                                                                                                                                                                                                                                                        "Give clear and useful answers."
                                                                                                                                                                                                                                                                    ),
                                                                                                                                                                                                                                                                                input=user_message
                                                                                                                                                                                                                                                                                        )

                                                                                                                                                                                                                                                                                                answer = response.output_text

                                                                                                                                                                                                                                                                                                        if not answer:
                                                                                                                                                                                                                                                                                                                    answer = "عذراً، لم أتمكن من إنشاء إجابة."

                                                                                                                                                                                                                                                                                                                            # تقسيم الإجابات الطويلة
                                                                                                                                                                                                                                                                                                                                    for i in range(0, len(answer), 4000):
                                                                                                                                                                                                                                                                                                                                                await update.message.reply_text(answer[i:i + 4000])

                                                                                                                                                                                                                                                                                                                                                    except Exception as e:
                                                                                                                                                                                                                                                                                                                                                            logging.exception("AI error")
                                                                                                                                                                                                                                                                                                                                                                    await update.message.reply_text(
                                                                                                                                                                                                                                                                                                                                                                                "عذراً، حدث خطأ أثناء معالجة طلبك. حاول مرة أخرى."
                                                                                                                                                                                                                                                                                                                                                                                        )


                                                                                                                                                                                                                                                                                                                                                                                        # تشغيل البوت
                                                                                                                                                                                                                                                                                                                                                                                        def main():

                                                                                                                                                                                                                                                                                                                                                                                            if not BOT_TOKEN:
                                                                                                                                                                                                                                                                                                                                                                                                    raise ValueError("BOT_TOKEN is missing")

                                                                                                                                                                                                                                                                                                                                                                                                        if not OPENAI_API_KEY:
                                                                                                                                                                                                                                                                                                                                                                                                                raise ValueError("OPENAI_API_KEY is missing")

                                                                                                                                                                                                                                                                                                                                                                                                                    app = Application.builder().token(BOT_TOKEN).build()

                                                                                                                                                                                                                                                                                                                                                                                                                        app.add_handler(CommandHandler("start", start))
                                                                                                                                                                                                                                                                                                                                                                                                                            app.add_handler(CommandHandler("help", help_command))

                                                                                                                                                                                                                                                                                                                                                                                                                                app.add_handler(
                                                                                                                                                                                                                                                                                                                                                                                                                                        MessageHandler(filters.TEXT & ~filters.COMMAND, chat)
                                                                                                                                                                                                                                                                                                                                                                                                                                            )

                                                                                                                                                                                                                                                                                                                                                                                                                                                print("Ali Smart Assistant is running...")

                                                                                                                                                                                                                                                                                                                                                                                                                                                    app.run_polling()


                                                                                                                                                                                                                                                                                                                                                                                                                                                    if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                                                                                                                                                                        main()
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
        CommandHandler,
            MessageHandler,
                ContextTypes,
                    filters
                    )

                    TOKEN = os.getenv("BOT_TOKEN")


                    async def                     async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):start(update: Update, context: ContextTypes.DEFAULT_TYPE):
                        await update.message.reply_text(
                                "مرحباً بك في Ali Smart Assistant 🤖\n"
                                        "أنا مساعدك الذكي، كيف يمكنني مساعدتك؟"
                                            )


                                            async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
                                                await update.message.reply_text(
                                                        "أرسل لي أي رسالة وسأرد عليك."
                                                            )


                                                            async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
                                                                text = update.message.text
                                                                    await update.message.reply_text(
                                                                            f"وصلت رسالتك: {text}\n\nأنا مساعدك الذكي 🤖"
                                                                                )


                                                                                def main():
                                                                                    if not TOKEN:
                                                                                            raise RuntimeError("BOT_TOKEN غير موجود")

                                                                                                app = ApplicationBuilder().token(TOKEN).build()

                                                                                                    app.add_handler(CommandHandler("start", start))
                                                                                                        app.add_handler(CommandHandler("help", help_command))
                                                                                                            app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_message))

                                                                                                                print("Bot is running...")
                                                                                                                    app.run_polling()


                                                                                                                    if __name__ =="main.py"()