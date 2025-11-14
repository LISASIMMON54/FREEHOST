# Simple Telegram Bot
Deploy to Render:
Go to https://render.com and create an account
Create a new Web Service
Connect your GitHub repository (or upload the files)
Configure the service with:
Build Command: pip install -r requirements.txt
Start Command: python main.py
Add Environment Variable:
Key: TELEGRAM_BOT_TOKEN
Value: Your actual bot token

This is a simple Telegram bot that can be easily hosted with minimal setup.

## Files Included
- `main.py`: Main bot code with basic functionality
- `requirements.txt`: Dependencies (python-telegram-bot)
- `README.md`: This file
- `SETUP.md`: Detailed setup instructions
- `bot_config.json`: Configuration file (pre-configured with your token)
- `run.sh`: Linux/Mac startup script
- `run.bat`: Windows startup script
- `start_bot.bat`: Windows script to start your bot with the provided token
- `start_bot.sh`: Linux/Mac script to start your bot with the provided token
- `test_bot.py`: Script to test if your bot token is valid
- `telegram_bot.zip`: Complete package for easy hosting

## Quick Setup

1. **Get your bot token**:
   - Open Telegram
   - Search for @BotFather
   - Create a new bot and copy the token
   - Or use the provided token in bot_config.json: 7811515965:AAEAazgcpcH1d-hZNYUJNlu2y-6VHKrvIcA

2. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

3. **Set your bot token**:
   ```
   export TELEGRAM_BOT_TOKEN="your_token_here"  # Linux/Mac
   set TELEGRAM_BOT_TOKEN="your_token_here"     # Windows
   ```
   Or use the provided token in bot_config.json (already configured)

4. **Run the bot**:
   ```
   python main.py
   ```

## Features
- `/start` - Welcome message
- `/help` - Help message
- `/about` - About the bot
- Echo functionality - repeats what you send it

## Hosting Options

### Local Hosting
Run the bot on your computer (requires constant internet connection)

### Cloud Hosting Platforms
- **Render**: Use render.yaml for easy deployment
- **PythonAnywhere**: Upload files and set environment variables
- **Railway**: Create project, upload files, deploy
- **Heroku**: Use Heroku CLI to deploy
- **Replit**: Import files and run directly

## Customization
Edit `main.py` to add more commands and functionality as needed.