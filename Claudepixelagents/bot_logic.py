from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
import logging

logger = logging.getLogger(__name__)

class BotLogic:
    def __init__(self):
        self.user_sessions = {}
        self.platforms = {
            "telegram": {
                "name": "Telegram Bot",
                "price": "$100-200",
                "keys": ["TELEGRAM_BOT_TOKEN"],
                "features": ["Commands", "Inline buttons", "Photos", "Files"]
            },
            "instagram": {
                "name": "Instagram Bot",
                "price": "$150-300",
                "keys": ["INSTAGRAM_ACCESS_TOKEN", "INSTAGRAM_BUSINESS_ID"],
                "features": ["Auto replies", "Stories", "Comments"]
            },
            "both": {
                "name": "Multi-Platform",
                "price": "$300-500",
                "keys": ["TELEGRAM_BOT_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "INSTAGRAM_BUSINESS_ID"],
                "features": ["Unified database", "Sync", "Cross-platform"]
            }
        }
    
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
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
    
    async def button_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        if query.data.startswith("platform_"):
            platform = query.data.replace("platform_", "")
            await self.handle_platform(update, platform)
    
    async def handle_platform(self, update: Update, platform: str):
        query = update.callback_query
        template = self.platforms[platform]
        
        text = f"""🎯 Selected: {template['name']}

💰 Price: {template['price']}
🔑 Keys needed: {', '.join(template['keys'])}

Features:
{chr(10).join(f'• {feature}' for feature in template['features'])}

🧠 Describe what bot you need:"""
        
        await query.edit_message_text(text)
        self.user_sessions[query.from_user.id]["step"] = "prompt"
        self.user_sessions[query.from_user.id]["platform"] = platform
    
    async def message_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        message = update.message.text
        
        if user_id not in self.user_sessions:
            await self.start(update, context)
            return
        
        step = self.user_sessions[user_id].get("step")
        
        if step == "prompt":
            await self.process_prompt(update, message)
        else:
            await update.message.reply_text("🤖 Use buttons for navigation")
    
    async def process_prompt(self, update: Update, prompt: str):
        user_id = update.effective_user.id
        platform = self.user_sessions[user_id].get("platform", "telegram")
        template = self.platforms[platform]
        
        text = f"""🧠 Prompt received for {template['name']}!

📝 Your request:
{prompt}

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
