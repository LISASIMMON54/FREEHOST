import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Define command handlers
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    await update.message.reply_text(f'Hi {user.first_name}! Welcome to our Telegram bot.')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    await update.message.reply_text('Help! This is a simple Telegram bot. Use /start to begin.')

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo the user message."""
    await update.message.reply_text(update.message.text)

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send information about the bot."""
    await update.message.reply_text('This is a simple Telegram bot created with python-telegram-bot library.')

async def main() -> None:
    """Start the bot."""
    # Get the bot token from environment variable or config
    TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    if not TOKEN:
        # Try to read from config file if exists
        try:
            import json
            with open('bot_config.json', 'r') as f:
                config = json.load(f)
                TOKEN = config.get('environment_variables', {}).get('TELEGRAM_BOT_TOKEN')
        except FileNotFoundError:
            pass
    
    if not TOKEN:
        print("Please set the TELEGRAM_BOT_TOKEN environment variable")
        return
    
    # Create the Application and pass it your bot's token
    application = Application.builder().token(TOKEN).build()

    # Register command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about))
    
    # Register message handler
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Run the bot until the user presses Ctrl-C
    print("Bot is running...")
    print("Press Ctrl+C to stop the bot")
    try:
        await application.run_polling()
    except KeyboardInterrupt:
        print("Bot stopped by user")
    except Exception as e:
        print(f"Bot encountered an error: {e}")
    finally:
        await application.stop()
        print("Bot application stopped")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())