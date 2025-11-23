# Discord Welcome Bot

A Discord bot that automatically sends a direct message (DM) to users when they join your server.

## Features

- Automatically sends a welcome DM to new members when they join the server
- Includes a clickable link to the introduction channel in the welcome message
- Automatically finds the introduction channel by name or can be configured via environment variable
- Customizable welcome message
- Error handling for users with DMs disabled

## Prerequisites

- Python 3.8 or higher
- A Discord bot token

## Setup Instructions

### 1. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section in the left sidebar
4. Click "Add Bot" and confirm
5. Under "Token", click "Reset Token" and copy the token (you'll need this later)
6. Enable the following Privileged Gateway Intents:
   - **Server Members Intent** (required for member join events)
   - **Message Content Intent** (if you want the bot to read messages)
7. Go to the "OAuth2" > "URL Generator" section
8. Select the "bot" scope
9. Select the following permissions:
   - Send Messages
   - Read Messages/View Channels
10. Copy the generated URL and open it in your browser to invite the bot to your server

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Bot

1. Copy the `.env.example` file to `.env`:
   ```bash
   copy .env.example .env
   ```
   (On Linux/Mac: `cp .env.example .env`)

2. Open the `.env` file and replace `your_bot_token_here` with your actual bot token from step 1.

3. (Optional) Add your introduction channel ID to the `.env` file:
   ```
   INTRODUCTION_CHANNEL_ID=your_channel_id_here
   ```
   - To get the channel ID: Enable Developer Mode in Discord (User Settings > Advanced > Developer Mode), right-click the channel, and select "Copy ID"
   - If not specified, the bot will automatically search for channels named: "introduction", "introductions", "intro", "welcome", or "new-members"

### 4. Run the Bot

```bash
python bot.py
```

The bot should now be online and will automatically send DMs to new members when they join your server!

## Customization

You can customize the welcome message by editing the `welcome_message` variable in the `on_member_join` function in `bot.py`.

### Introduction Channel

The bot automatically finds your introduction channel in two ways:
1. **By Channel ID** (recommended): Set `INTRODUCTION_CHANNEL_ID` in your `.env` file
2. **By Channel Name**: The bot will search for channels with common names like "introduction", "introductions", "intro", "welcome", or "new-members"

If no introduction channel is found, the welcome message will still be sent but without the clickable link.

## Troubleshooting

- **Bot doesn't send DMs**: Make sure the "Server Members Intent" is enabled in the Discord Developer Portal
- **Permission errors**: Ensure the bot has the necessary permissions in your server
- **DMs disabled**: Some users may have DMs from server members disabled. The bot will log this but won't crash

## Security Note

Never commit your `.env` file to version control. It contains your bot token which should be kept secret.

