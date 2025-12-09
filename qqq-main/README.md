# Human User Bot

A Telegram bot that mimics human-like behavior using AI-powered responses. The bot simulates natural conversation patterns including typing delays, random emoji usage, and sticker responses.

## Features

- 🤖 AI-powered responses using OpenAI's GPT models
- 💬 Natural conversation with human-like behavior patterns
- 📝 Persistent conversation history using SQLite
- ⏰ Do Not Disturb (DND) mode for quiet hours
- 🎨 Random sticker responses based on mood
- ⌨️ Typing simulation and response delays
- 📊 Conversation statistics and summaries

## Requirements

- Python 3.8 or higher
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- Telegram API credentials (from [my.telegram.org](https://my.telegram.org))
- OpenAI API key (from [platform.openai.com](https://platform.openai.com))

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and fill in all required values (see [Environment Variables](#environment-variables) section).

4. **Verify your setup:**
   ```bash
   python verify_setup.py
   ```
   
   This will check that all files are present, dependencies are installed, and configuration is complete.

5. **Update sticker IDs (optional):**
   
   Edit `stickers.json` with actual Telegram sticker file IDs. To get sticker IDs:
   - Send stickers to your bot
   - Log the `file_id` from the sticker object
   - Update `stickers.json` with the real IDs

## Environment Variables

### Required Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `TELEGRAM_API_ID` | Telegram API ID from my.telegram.org | `12345678` |
| `TELEGRAM_API_HASH` | Telegram API Hash from my.telegram.org | `abc123def456...` |
| `BOT_TOKEN` | Bot token from @BotFather | `123456:ABC-DEF...` |
| `OWNER_ID` | Your Telegram user ID | `987654321` |
| `OPENAI_API_KEY` | OpenAI API key | `sk-...` |

### Optional Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_MODEL` | OpenAI model to use | `gpt-3.5-turbo` |
| `OPENAI_MAX_TOKENS` | Maximum tokens per response | `500` |
| `OPENAI_TEMPERATURE` | Response creativity (0.0-2.0) | `0.7` |
| `DB_PATH` | SQLite database file path | `bot_data.db` |
| `LOG_LEVEL` | Logging level | `INFO` |
| `LOG_FILE` | Log file path | `bot.log` |
| `DND_ENABLED` | Enable Do Not Disturb mode | `true` |
| `DND_START_HOUR` | DND start hour (24h format) | `23` |
| `DND_END_HOUR` | DND end hour (24h format) | `7` |
| `RESPONSE_DELAY_MIN` | Minimum response delay (seconds) | `2` |
| `RESPONSE_DELAY_MAX` | Maximum response delay (seconds) | `8` |
| `TYPING_SPEED` | Typing speed (seconds per char) | `0.05` |
| `RANDOM_EMOJI_CHANCE` | Chance to add emoji (0.0-1.0) | `0.1` |
| `STICKER_RESPONSE_CHANCE` | Chance to send sticker (0.0-1.0) | `0.15` |

## Usage

### Running the Bot

```bash
python -m bot.main
```

Or:

```bash
python3 -m bot.main
```

The bot will:
1. Validate configuration
2. Initialize the database
3. Connect to Telegram
4. Start responding to messages

### Available Commands

| Command | Description | Owner Only |
|---------|-------------|------------|
| `/start` | Start the bot and see welcome message | No |
| `/help` | Show available commands | No |
| `/clear` | Clear conversation history | Yes |
| `/stats` | Show conversation statistics | No |
| `/summary` | Get AI-generated conversation summary | No |
| `/dnd` | Check Do Not Disturb status | No |

### Usage Examples

**Basic conversation:**
```
User: Hello!
Bot: Hey there! 😊 How can I help you today?

User: What's the weather like?
Bot: I don't have access to real-time weather data, but I'd be happy to chat about it! Where are you located?
```

**Getting statistics:**
```
User: /stats
Bot: 📊 Conversation Statistics:

Total messages: 42
Your messages: 21
My messages: 21
```

**Clearing history (owner only):**
```
User: /clear
Bot: ✅ Conversation history cleared!
```

## Project Structure

```
.
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── main.py              # Main entry point and message handlers
│   ├── config.py            # Configuration management
│   ├── behavior.py          # Human-like behavior simulation
│   ├── history.py           # Conversation history management
│   └── ai_handler.py        # OpenAI API integration
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
├── stickers.json           # Sticker file IDs by mood
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Behavior Configuration

The bot simulates human-like behavior through several mechanisms:

### Response Delays
The bot waits a random amount of time before responding (configurable via `RESPONSE_DELAY_MIN` and `RESPONSE_DELAY_MAX`).

### Typing Simulation
Displays "typing..." status for a duration based on message length (controlled by `TYPING_SPEED`).

### Random Emojis
Occasionally adds emojis to responses based on `RANDOM_EMOJI_CHANCE` probability.

### Sticker Responses
May send a sticker before or after text responses based on `STICKER_RESPONSE_CHANCE` probability.

### Do Not Disturb
During DND hours, the bot ignores incoming messages to simulate sleep or unavailability.

## Database Schema

The bot uses SQLite with the following tables:

### `messages`
- `id`: Primary key
- `chat_id`: Telegram chat ID
- `user_id`: Telegram user ID
- `message_id`: Telegram message ID
- `role`: Message role (user/assistant)
- `content`: Message content
- `timestamp`: Message timestamp

### `chat_contexts`
- `chat_id`: Primary key
- `system_prompt`: Custom system prompt for chat
- `last_interaction`: Last interaction timestamp

## Development

### Adding New Commands

1. Add a new handler in `bot/main.py`:
   ```python
   @app.on_message(filters.command("mycommand") & filters.private)
   async def my_command(client: Client, message: Message):
       # Your command logic here
       pass
   ```

2. Update the help text in `/help` command.

### Customizing AI Behavior

Edit the system prompt in `bot/ai_handler.py` or set custom prompts per chat using the database.

### Adding Custom Stickers

1. Send stickers to your bot
2. Log the `file_id` from the sticker message
3. Add the IDs to `stickers.json` under appropriate mood categories

## Troubleshooting

### Bot doesn't respond
- Check that all required environment variables are set
- Verify your bot token is valid
- Ensure OpenAI API key has credits
- Check logs in `bot.log`

### Database errors
- Ensure write permissions for `DB_PATH` directory
- Delete `bot_data.db` to reset database

### OpenAI API errors
- Verify API key is valid and has credits
- Check rate limits
- Try reducing `OPENAI_MAX_TOKENS`

### Import errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Use Python 3.8 or higher

## Security Notes

- Never commit `.env` file to version control
- Keep your API keys and tokens secure
- Use `OWNER_ID` to restrict sensitive commands
- Regularly rotate API keys
- Review conversation logs for sensitive data

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for similar problems
- Review the troubleshooting section in this README
