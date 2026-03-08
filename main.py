import os
import re
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp

# --- إعداداتك ---
TOKEN = '8596506899:AAFRYJZDgld4DrLoOZj42DScxuYaa-F1W9E'  # التوكن بتاعك
CHANNEL_ID = '@mnsh_k'     # يوزر قناتك
# ----------------

async def is_subscribed(context, user_id):
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status in ['member', 'administrator', 'creator']
    except:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if await is_subscribed(context, user_id):
        await update.message.reply_text("أهلاً بك! ابعت الرابط وهنزلهولك بأعلى جودة HD متاحة. 🎬")
    else:
        keyboard = [[InlineKeyboardButton("اشترك في القناة أولاً 📢", url=f"https://t.me/{CHANNEL_ID.replace('@', '')}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(f"يجب الاشتراك في القناة أولاً لاستخدام البوت:\n{CHANNEL_ID}", reply_markup=reply_markup)

async def handle_download(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    url = update.message.text

    if not await is_subscribed(context, user_id):
        await start(update, context)
        return

    if not url.startswith("http"):
        await update.message.reply_text("بعت رابط غلط يا بطل!")
        return

    msg = await update.message.reply_text("🚀 جاري سحب الفيديو بأعلى جودة HD... انتظر ثواني")

    # إعدادات الجودة العالية HD
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': 'video_hd.mp4',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        await update.message.reply_video(video=open('video_hd.mp4', 'rb'), caption="تم التحميل بجودة HD ✅")
        os.remove('video_hd.mp4')
        await msg.delete()
    except Exception as e:
        await update.message.reply_text("حدث خطأ، ممكن الفيديو محمي أو الرابط غير مدعوم.")
        print(e)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_download))
    print("✅ البوت شغال دلوقت وبيدعم جودة HD!")
    app.run_polling()

if __name__ == '__main__':
    main()
