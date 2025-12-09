"""Main entry point for the Human User Bot."""

import asyncio
import logging
import sys
from pathlib import Path

from pyrogram import Client, filters
from pyrogram.types import Message

from .config import config
from .behavior import behavior_manager
from .history import history_manager
from .ai_handler import ai_handler


logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL.upper()),
    format=config.LOG_FORMAT,
    handlers=[
        logging.FileHandler(config.LOG_FILE) if config.LOG_FILE else logging.NullHandler(),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


app = Client(
    "human_user_bot",
    api_id=config.TELEGRAM_API_ID,
    api_hash=config.TELEGRAM_API_HASH,
    bot_token=config.BOT_TOKEN
)


@app.on_message(filters.command("start") & filters.private)
async def start_command(client: Client, message: Message):
    """Handle /start command."""
    welcome_text = (
        "👋 Hello! I'm the Human User Bot.\n\n"
        "I'm designed to chat with you in a natural, human-like way. "
        "Just send me a message and I'll respond!\n\n"
        "Commands:\n"
        "/help - Show available commands\n"
        "/clear - Clear conversation history\n"
        "/stats - Show conversation statistics\n"
        "/summary - Get a summary of our conversation"
    )

    await behavior_manager.send_with_behavior(
        client,
        message.chat.id,
        welcome_text,
        reply_to_message_id=message.id
    )


@app.on_message(filters.command("help") & filters.private)
async def help_command(client: Client, message: Message):
    """Handle /help command."""
    help_text = (
        "🤖 Human User Bot Commands:\n\n"
        "/start - Start the bot\n"
        "/help - Show this help message\n"
        "/clear - Clear conversation history\n"
        "/stats - Show conversation statistics\n"
        "/summary - Get a summary of our conversation\n"
        "/dnd - Check Do Not Disturb status\n\n"
        "Just send me any message to chat!"
    )

    await behavior_manager.send_with_behavior(
        client,
        message.chat.id,
        help_text,
        reply_to_message_id=message.id
    )


@app.on_message(filters.command("clear") & filters.private)
async def clear_command(client: Client, message: Message):
    """Handle /clear command."""
    if message.from_user.id != config.OWNER_ID:
        await message.reply_text("⛔ This command is only available to the bot owner.")
        return

    await history_manager.clear_history(message.chat.id)
    await behavior_manager.send_with_behavior(
        client,
        message.chat.id,
        "✅ Conversation history cleared!",
        reply_to_message_id=message.id
    )


@app.on_message(filters.command("stats") & filters.private)
async def stats_command(client: Client, message: Message):
    """Handle /stats command."""
    stats = await history_manager.get_chat_stats(message.chat.id)

    stats_text = (
        f"📊 Conversation Statistics:\n\n"
        f"Total messages: {stats['total_messages']}\n"
        f"Your messages: {stats['user_messages']}\n"
        f"My messages: {stats['bot_messages']}"
    )

    await behavior_manager.send_with_behavior(
        client,
        message.chat.id,
        stats_text,
        reply_to_message_id=message.id
    )


@app.on_message(filters.command("summary") & filters.private)
async def summary_command(client: Client, message: Message):
    """Handle /summary command."""
    await client.send_chat_action(message.chat.id, "typing")

    summary = await ai_handler.summarize_conversation(message.chat.id)

    summary_text = f"📝 Conversation Summary:\n\n{summary}"

    await behavior_manager.send_with_behavior(
        client,
        message.chat.id,
        summary_text,
        reply_to_message_id=message.id
    )


@app.on_message(filters.command("dnd") & filters.private)
async def dnd_command(client: Client, message: Message):
    """Handle /dnd command."""
    is_dnd = behavior_manager.is_dnd_time()

    if is_dnd:
        dnd_text = (
            f"🌙 Do Not Disturb is currently ACTIVE\n"
            f"Hours: {config.DND_START_HOUR}:00 - {config.DND_END_HOUR}:00"
        )
    else:
        dnd_text = (
            f"☀️ Do Not Disturb is currently INACTIVE\n"
            f"DND Hours: {config.DND_START_HOUR}:00 - {config.DND_END_HOUR}:00"
        )

    await behavior_manager.send_with_behavior(
        client,
        message.chat.id,
        dnd_text,
        reply_to_message_id=message.id
    )


@app.on_message(filters.text & filters.private & ~filters.command([
    "start", "help", "clear", "stats", "summary", "dnd"
]))
async def handle_message(client: Client, message: Message):
    """Handle regular text messages."""
    if behavior_manager.is_dnd_time():
        logger.info(f"Message received during DND time from {message.from_user.id}")
        return

    try:
        await history_manager.add_message(
            chat_id=message.chat.id,
            user_id=message.from_user.id,
            message_id=message.id,
            role="user",
            content=message.text
        )

        system_prompt = await history_manager.get_system_prompt(message.chat.id)
        response_text = await ai_handler.generate_response(
            chat_id=message.chat.id,
            user_message=message.text,
            system_prompt=system_prompt
        )

        if behavior_manager.should_send_sticker():
            sticker_id = behavior_manager.get_random_sticker()
            if sticker_id:
                await asyncio.sleep(1)
                await client.send_sticker(message.chat.id, sticker_id)

        sent_message = await behavior_manager.send_with_behavior(
            client,
            message.chat.id,
            response_text,
            reply_to_message_id=message.id
        )

        await history_manager.add_message(
            chat_id=message.chat.id,
            user_id=client.me.id,
            message_id=sent_message.id,
            role="assistant",
            content=response_text
        )

    except Exception as e:
        logger.error(f"Error handling message: {e}", exc_info=True)
        await message.reply_text("❌ Sorry, I encountered an error processing your message.")


async def main():
    """Main function to run the bot."""
    try:
        config.validate()
        logger.info("Configuration validated successfully")

        await history_manager.init_db()
        logger.info("Database initialized")

        logger.info("Starting bot...")
        await app.start()
        logger.info(f"Bot started as @{app.me.username}")

        await asyncio.Event().wait()

    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
    finally:
        await app.stop()
        logger.info("Bot stopped")


if __name__ == "__main__":
    asyncio.run(main())
