"""Human-like behavior simulation for the bot."""

import asyncio
import random
import json
from typing import Optional, List
from datetime import datetime
from pathlib import Path

from pyrogram import Client
from pyrogram.types import Message

from .config import config


class BehaviorManager:
    """Manages human-like behavior patterns for the bot."""

    def __init__(self):
        self.stickers = self._load_stickers()

    def _load_stickers(self) -> dict:
        """Load sticker file IDs from stickers.json."""
        stickers_path = Path("stickers.json")
        if stickers_path.exists():
            with open(stickers_path, "r") as f:
                return json.load(f)
        return {}

    def is_dnd_time(self) -> bool:
        """Check if current time is within Do Not Disturb hours."""
        if not config.DND_ENABLED:
            return False

        current_hour = datetime.now().hour
        start = config.DND_START_HOUR
        end = config.DND_END_HOUR

        if start < end:
            return start <= current_hour < end
        else:
            return current_hour >= start or current_hour < end

    async def simulate_typing(self, client: Client, chat_id: int, text: str):
        """Simulate human-like typing behavior."""
        typing_time = len(text) * config.TYPING_SPEED
        typing_time = max(1, min(typing_time, 10))

        await client.send_chat_action(chat_id, "typing")
        await asyncio.sleep(typing_time)

    async def random_delay(self):
        """Add a random delay to simulate human response time."""
        delay = random.uniform(config.RESPONSE_DELAY_MIN, config.RESPONSE_DELAY_MAX)
        await asyncio.sleep(delay)

    def should_send_sticker(self) -> bool:
        """Determine if a sticker should be sent based on probability."""
        return random.random() < config.STICKER_RESPONSE_CHANCE

    def should_add_emoji(self) -> bool:
        """Determine if an emoji should be added based on probability."""
        return random.random() < config.RANDOM_EMOJI_CHANCE

    def get_random_sticker(self, mood: Optional[str] = None) -> Optional[str]:
        """Get a random sticker file ID based on mood."""
        if not self.stickers:
            return None

        if mood and mood in self.stickers:
            sticker_list = self.stickers[mood]
        else:
            all_stickers = []
            for sticker_list in self.stickers.values():
                all_stickers.extend(sticker_list)
            sticker_list = all_stickers

        if sticker_list:
            return random.choice(sticker_list)

        return None

    def add_random_emoji(self, text: str) -> str:
        """Add a random emoji to the text if probability check passes."""
        if not self.should_add_emoji():
            return text

        emojis = ["😊", "😄", "🤔", "👍", "👌", "😅", "😎", "🙂", "😉", "🤗"]
        emoji = random.choice(emojis)

        return f"{text} {emoji}"

    async def send_with_behavior(
        self,
        client: Client,
        chat_id: int,
        text: str,
        reply_to_message_id: Optional[int] = None
    ) -> Message:
        """Send a message with human-like behavior patterns."""
        await self.random_delay()
        await self.simulate_typing(client, chat_id, text)

        text = self.add_random_emoji(text)

        return await client.send_message(
            chat_id,
            text,
            reply_to_message_id=reply_to_message_id
        )


behavior_manager = BehaviorManager()
