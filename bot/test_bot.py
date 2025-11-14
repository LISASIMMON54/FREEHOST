import os
import asyncio
from telegram import Bot

async def test_bot():
    """Test if the bot token is valid"""
    token = "7811515965:AAEAazgcpcH1d-hZNYUJNlu2y-6VHKrvIcA"
    
    try:
        bot = Bot(token=token)
        bot_info = await bot.get_me()
        print(f"Bot authenticated successfully!")
        print(f"Bot username: {bot_info.username}")
        print(f"Bot ID: {bot_info.id}")
        print(f"Bot first name: {bot_info.first_name}")
        return True
    except Exception as e:
        print(f"Error authenticating bot: {e}")
        return False

if __name__ == "__main__":
    asyncio.run(test_bot())