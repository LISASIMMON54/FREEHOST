# Telegram Bot Setup Instructions

## Prerequisites
1. Python 3.8 or higher
2. pip (Python package installer)

## Setup Steps

1. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

2. **Get your bot token**:
   - Open Telegram
   - Search for @BotFather
   - Start a chat with BotFather
   - Send `/newbot` command
   - Follow the instructions to create your bot
   - Copy the HTTP API token provided by BotFather

3. **Set the bot token**:
   - Option 1: Set environment variable
     ```
     export TELEGRAM_BOT_TOKEN="your_token_here"  # On Linux/Mac
     set TELEGRAM_BOT_TOKEN="your_token_here"     # On Windows
     ```
   - Option 2: Update bot_config.json with your token

4. **Run the bot**:
   ```
   python main.py
   ```

## Hosting Options

### Local Hosting
- Run the bot on your computer
- Keep your computer running and connected to the internet

### Cloud Hosting
- Platforms like PythonAnywhere, Heroku, Railway, or Render
- Upload all files and set the TELEGRAM_BOT_TOKEN environment variable
- The bot will run continuously

### Hosting on Render (Detailed)
1. Create an account at https://render.com
2. Fork this repository or upload all files
3. Create a new Web Service
4. Connect your repository or upload files
5. Configure the service:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python main.py`
6. Add Environment Variable:
   - Key: `TELEGRAM_BOT_TOKEN`
   - Value: Your token from @BotFather
7. Deploy the service

For more detailed Render deployment instructions, see RENDER.md

## Files Included
- `main.py`: Main bot code
- `requirements.txt`: Dependencies list
- `README.md`: Documentation
- `SETUP.md`: Detailed setup instructions
- `RENDER.md`: Render deployment guide
- `render.yaml`: Render deployment configuration
- `bot_config.json`: Configuration file (pre-configured with your token)
- `run.sh`: Linux/Mac startup script
- `run.bat`: Windows startup script
- `start_bot.bat`: Windows script to start your bot with the provided token
- `start_bot.sh`: Linux/Mac script to start your bot with the provided token
- `test_bot.py`: Script to test if your bot token is valid
- `telegram_bot.zip`: Zip file with all files

## Commands
- `/start`: Welcome message
- `/help`: Help information
- `/about`: Bot information
- Any text message will be echoed back

## Customization
Edit `main.py` to add more commands and functionality.