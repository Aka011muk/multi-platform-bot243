from flask import Flask, request, jsonify
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters
import asyncio
import logging
from bot_logic import BotLogic

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Глобальные переменные
telegram_app = None
bot_logic = None

def setup_bot():
    global telegram_app, bot_logic
    
    telegram_app = Application.builder().token("7667067818:AAEI-DV7FEYN7l1T7LaB9EEufnXq7MgvA08").build()
    bot_logic = BotLogic()
    
    telegram_app.add_handler(CommandHandler("start", bot_logic.start))
    telegram_app.add_handler(CallbackQueryHandler(bot_logic.button_handler))
    telegram_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, bot_logic.message_handler))
    
    logger.info("Bot configured for Replit!")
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
        logger.error(f"Webhook error: {e}")
        return jsonify({'status': 'error'}), 500
    finally:
        loop.close()

if __name__ == "__main__":
    logger.info("Starting Multi-Platform Bot on Replit...")
    
    if setup_bot():
        try:
            telegram_app.bot.set_webhook(url="https://multi-platform-bot.repl.co/webhook")
            logger.info("Webhook set successfully!")
        except Exception as e:
            logger.error(f"Webhook error: {e}")
        
        app.run(host='0.0.0.0', port=8080, debug=False)
    else:
        logger.error("Bot setup failed")
        app.run(host='0.0.0.0', port=8080, debug=False)
