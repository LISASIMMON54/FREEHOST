# Hosting Your Telegram Bot on Render

This guide will help you deploy your Telegram bot on Render, a cloud hosting platform.

## Prerequisites

1. A Render account (free at https://render.com)
2. Your Telegram bot token from @BotFather
3. This repository or the zip file with all bot files

## Deployment Steps

### Step 1: Fork or Upload Your Code

Option A: GitHub Repository
1. Push your bot code to a GitHub repository
2. Connect your GitHub account to Render

Option B: Direct Upload
1. Create a new Web Service on Render
2. Choose "Build and deploy from a Git repository"
3. Select "Public repository" and use your repository URL

### Step 2: Configure the Web Service

1. Go to your Render Dashboard
2. Click "New+" and select "Web Service"
3. Connect to your repository or upload your code
4. Fill in the settings:
   - Name: Give your bot a name (e.g., "telegram-bot")
   - Region: Choose the region closest to you
   - Branch: main (or master)
   - Root Directory: Leave empty if files are in root
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python main.py`

### Step 3: Set Environment Variables

1. In the "Environment Variables" section, add:
   - Key: `TELEGRAM_BOT_TOKEN`
   - Value: Your actual bot token from @BotFather

### Step 4: Deploy

1. Click "Create Web Service"
2. Render will automatically build and deploy your bot
3. Wait for the deployment to complete (this may take a few minutes)

## Important Notes

### Web Services vs. Background Workers

Telegram bots work best as background workers since they don't serve web traffic. However, for simplicity, we're using a web service with a long-running process.

### Keeping Your Bot Alive

Render free tier has limitations on always-on services. For a production bot, consider:
1. Upgrading to a paid plan
2. Using Render's cron jobs to periodically ping your service
3. Switching to a background worker setup

## Troubleshooting

### Common Issues

1. **Bot not responding**:
   - Check that your TELEGRAM_BOT_TOKEN is correct
   - Ensure the bot is running in Render logs
   - Verify no errors in the application logs

2. **Deployment failures**:
   - Check the build logs for dependency installation issues
   - Ensure requirements.txt lists all needed packages
   - Verify Python version compatibility

3. **Application crashes**:
   - Check runtime logs for error messages
   - Ensure all environment variables are set correctly
   - Verify your bot token is valid

### Viewing Logs

1. Go to your service dashboard on Render
2. Click on "Logs" to see real-time application output
3. Look for any error messages or exceptions

## Advanced Configuration

### Using Worker Configuration (Recommended)

For a more reliable setup, you can configure your bot as a background worker:

1. Create a `render.yaml` file in your repository:
   ```yaml
   services:
     - type: worker
       name: telegram-bot
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: python main.py
       envVars:
         - key: TELEGRAM_BOT_TOKEN
           sync: false
   ```

2. This tells Render to run your bot as a background worker instead of a web service.

## Updating Your Bot

To update your bot after making changes:

1. Commit and push your changes to GitHub
2. Render will automatically redeploy your bot
3. Or manually trigger a deploy from the Render dashboard

## Cost Considerations

- Render's free tier includes:
  - 512 MB RAM
  - 10 GB bandwidth
  - 512 GB storage
  - Sleeps after 15 minutes of inactivity for web services
  
For a production bot, consider upgrading to a paid plan for always-on availability.