# Discord Bot with FastAPI Integration

A feature-rich Discord bot built with discord.py that includes moderation commands, channel management utilities, and an integrated FastAPI server for external control.

## Features

### Bot Commands

#### Basic Commands
- `!helloworld` - Prefix command that sends a "Hello, World!" message
- `/byeworld` - Slash command to say goodbye
- `/greet` - Hybrid command that sends greetings

#### Channel Management
- `/textchannels` - Lists all text channels in the server
- `/sendtochannel` - Displays all channels with their IDs
- `/channelsbytype <type>` - Filter channels by type (all, text, voice, category, stage)
- `/channeloption <channel_id>` - Send a message to a specific channel by ID
- `/channeloptions <channel>` - Send a message to a specified text channel
- `/sendmsgtochannel <channel> <message>` - Send a custom message to a specific channel (blocks same-channel sending)

#### Hybrid Group Commands
- `/channels text` - Lists all text channels with IDs

### Moderation Commands (Cog)

All moderation commands use the `/moderate` prefix:

- `/moderate kick <member>` - Kick a member from the server
- `/moderate ban <member>` - Ban a member from the server
- `/moderate unban <member>` - Unban a member from the server

### FastAPI Integration

The bot includes a built-in REST API server running on port 8000:

**Available Endpoints:**
- `GET /health` - Health check endpoint (returns status)
- `GET /ping` - Ping endpoint (returns "pong")

API server runs at: `http://127.0.0.1:8000`

## Installation

### Prerequisites

- Python 3.8 or higher
- Discord Bot Token

### Required Packages

```bash
pip install discord.py fastapi uvicorn
```

## Setup

1. **Clone or download the repository**

2. **Set up the Discord Bot:**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Create a new application
   - Go to the "Bot" section and create a bot
   - Enable "Message Content Intent" under Privileged Gateway Intents
   - Copy the bot token

3. **Configure the bot:**
   - Open `main.py`
   - Replace `"ACCESS KEY"` at the bottom with your bot token:
   ```python
   bot.run("YOUR_BOT_TOKEN_HERE")
   ```

4. **Create the Cogs directory:**
   ```
   project/
   ├── main.py
   └── Cogs/
       ├── Api.py
       ├── Moderator.py
       └── mycommand.py
   ```

5. **Invite the bot to your server:**
   - In the Developer Portal, go to OAuth2 > URL Generator
   - Select scopes: `bot`, `applications.commands`
   - Select bot permissions: Administrator (or customize as needed)
   - Copy and open the generated URL

## Running the Bot

```bash
python main.py
```

The bot will:
1. Load the API and Moderator cogs
2. Sync slash commands with Discord
3. Start the FastAPI server on port 8000
4. Display "Logged in as [BotName]" when ready

## Project Structure

```
project/
├── main.py           # Main bot file with core commands
└── Cogs/
    ├── Api.py        # FastAPI integration cog
    ├── Moderator.py  # Moderation commands cog
    └── mycommand.py  # Example cog (commented out)
```

## Code Overview

### Main Bot (main.py)
- Configures bot with command prefix `!` and message content intent
- Defines hybrid commands (work as both prefix and slash commands)
- Implements channel management utilities
- Loads cogs on startup

### API Cog (Api.py)
- Integrates FastAPI with the Discord bot
- Runs asynchronously alongside the bot
- Provides REST endpoints for external interactions
- Uses APIRouter for modular route management

### Moderator Cog (Moderator.py)
- Implements moderation commands as a command group
- Provides kick, ban, and unban functionality
- Uses hybrid commands for flexibility

## Usage Examples

### Channel Management
```
/channelsbytype text          # List all text channels
/sendmsgtochannel #general "Hello everyone!"  # Send message to #general
```

### Moderation
```
/moderate kick @username      # Kick a user
/moderate ban @username       # Ban a user
/moderate unban @username     # Unban a user
```

### API Access
```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/ping
```

## Important Notes

- **Security:** Never commit your bot token to version control. Use environment variables in production.
- **Permissions:** Ensure the bot has appropriate permissions for moderation commands.
- **Intents:** Message content intent must be enabled in the Discord Developer Portal.
- **Command Sync:** Slash commands may take up to an hour to appear globally, but sync instantly in development guilds.

## Known Issues

- In `main.py`, there's a duplicate function name `channeloptions` defined multiple times (lines 88, 95, and 106). Consider renaming these functions.
- The `channelsbytype` command has a bug in the "voice" section where it iterates over `text_channels` instead of `voice_channels`.

## Future Enhancements

- Implement the `POST_ban_user` endpoint in the API cog
- Add error handling for missing permissions
- Create additional moderation features (mute, warn, etc.)
- Add logging functionality
- Implement database integration for persistent data

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available for educational purposes.