from flask import Flask, request, jsonify
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters
import asyncio
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MultiPlatformBot:
    def __init__(self):
        self.user_sessions = {}
        self.platforms = {
            "telegram": {"name": "Telegram Bot", "price": "$100-200"},
            "instagram": {"name": "Instagram Bot", "price": "$150-300"},
            "both": {"name": "Multi-Platform", "price": "$300-500"}
        }
    
    async def start(self, update, context):
        user_id = update.effective_user.id
        text = """🚀 Multi-Platform Bot Architect

🤖 System keys working:
✅ Telegram Bot - active
✅ Groq API - ready

🎯 Creating bots for platforms:
📱 Telegram Bot - $100-200
📸 Instagram Bot - $150-300
🔄 Multi-Platform - $300-500

🧠 Choose platform:"""
        
        keyboard = [
            [InlineKeyboardButton("📱 Telegram Bot", callback_data="platform_telegram")],
            [InlineKeyboardButton("📸 Instagram Bot", callback_data="platform_instagram")],
            [InlineKeyboardButton("🔄 Multi-Platform", callback_data="platform_both")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(text, reply_markup=reply_markup)
        self.user_sessions[user_id] = {"step": "platform_selection"}
    
    async def button_handler(self, update, context):
        query = update.callback_query
        await query.answer()
        
        if query.data.startswith("platform_"):
            platform = query.data.replace("platform_", "")
            await self.handle_platform(update, platform)
    
    async def handle_platform(self, update, platform):
        query = update.callback_query
        template = self.platforms[platform]
        
        text = f"""🎯 Selected: {template['name']}

💰 Price: {template['price']}

🧠 Describe what bot you need:"""
        
        await query.edit_message_text(text)
        self.user_sessions[query.from_user.id]["step"] = "prompt"
        self.user_sessions[query.from_user.id]["platform"] = platform
    
    async def message_handler(self, update, context):
        user_id = update.effective_user.id
        message = update.message.text
        
        if user_id not in self.user_sessions:
            await self.start(update, context)
            return
        
        step = self.user_sessions[user_id].get("step")
        
        if step == "prompt":
            platform = self.user_sessions[user_id].get("platform", "telegram")
            template = self.platforms[platform]
            
            text = f"""🧠 Prompt received for {template['name']}!

📝 Your request:
{message}

🎉 {template['name']} will be created!

💰 Ready to earn: {template['price']}

🔄 Choose next action:"""
            
            keyboard = [
                [InlineKeyboardButton("🧠 Create another bot", callback_data="platform_telegram")],
                [InlineKeyboardButton("📱 Try different platform", callback_data="platform_instagram")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(text, reply_markup=reply_markup)
            self.user_sessions[user_id] = {"step": "platform_selection"}

# Глобальные переменные
telegram_app = None
bot_instance = None

def setup_bot():
    global telegram_app, bot_instance
    
    telegram_app = Application.builder().token("7667067818:AAEI-DV7FEYN7l1T7LaB9EEufnXq7MgvA08").build()
    bot_instance = MultiPlatformBot()
    
    telegram_app.add_handler(CommandHandler("start", bot_instance.start))
    telegram_app.add_handler(CallbackQueryHandler(bot_instance.button_handler))
    telegram_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, bot_instance.message_handler))
    
    logger.info("Bot configured!")
    return True

@app.route('/')
def home():
    return jsonify({'service': 'Multi-Platform Bot Architect', 'status': 'running'})

@app.route('/webhook', methods=['POST'])
def webhook():
    if not telegram_app:
        return jsonify({'error': 'Bot not initialized'}), 500
    
    update = Update.de_json(request.get_json(force=True), telegram_app.bot)
    
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    try:
        loop.run_until_complete(telegram_app.process_update(update))
        return jsonify({'status': 'ok'})
    except Exception as e:
        logger.error(f"Error: {e}")
        return jsonify({'status': 'error'}), 500
    finally:
        loop.close()

if __name__ == "__main__":
    logger.info("Starting bot...")
    
    if setup_bot():
        try:
            telegram_app.bot.set_webhook(url="https://multi-platform-bot.repl.co/webhook")
            logger.info("Webhook set!")
        except Exception as e:
            logger.error(f"Webhook error: {e}")
        
        app.run(host='0.0.0.0', port=8080, debug=False)
    else:
        logger.error("Setup failed")
        app.run(host='0.0.0.0', port=8080, debug=False)
