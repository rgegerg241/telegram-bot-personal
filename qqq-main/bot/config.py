"""Configuration management for the Human User Bot."""

import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Bot configuration loaded from environment variables."""

    # Telegram Configuration
    TELEGRAM_API_ID: int = int(os.getenv("TELEGRAM_API_ID", "0"))
    TELEGRAM_API_HASH: str = os.getenv("TELEGRAM_API_HASH", "")
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    OWNER_ID: int = int(os.getenv("OWNER_ID", "0"))

    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    OPENAI_MAX_TOKENS: int = int(os.getenv("OPENAI_MAX_TOKENS", "500"))
    OPENAI_TEMPERATURE: float = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))

    # Database Configuration
    DB_PATH: str = os.getenv("DB_PATH", "bot_data.db")

    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[str] = os.getenv("LOG_FILE", "bot.log")
    LOG_FORMAT: str = os.getenv(
        "LOG_FORMAT",
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Do Not Disturb (DND) Configuration
    DND_START_HOUR: int = int(os.getenv("DND_START_HOUR", "23"))
    DND_END_HOUR: int = int(os.getenv("DND_END_HOUR", "7"))
    DND_ENABLED: bool = os.getenv("DND_ENABLED", "true").lower() == "true"

    # Behavior Configuration
    RESPONSE_DELAY_MIN: int = int(os.getenv("RESPONSE_DELAY_MIN", "2"))
    RESPONSE_DELAY_MAX: int = int(os.getenv("RESPONSE_DELAY_MAX", "8"))
    TYPING_SPEED: float = float(os.getenv("TYPING_SPEED", "0.05"))
    RANDOM_EMOJI_CHANCE: float = float(os.getenv("RANDOM_EMOJI_CHANCE", "0.1"))
    STICKER_RESPONSE_CHANCE: float = float(os.getenv("STICKER_RESPONSE_CHANCE", "0.15"))

    @classmethod
    def validate(cls) -> bool:
        """Validate that all required configuration is present."""
        required_fields = [
            ("TELEGRAM_API_ID", cls.TELEGRAM_API_ID),
            ("TELEGRAM_API_HASH", cls.TELEGRAM_API_HASH),
            ("BOT_TOKEN", cls.BOT_TOKEN),
            ("OWNER_ID", cls.OWNER_ID),
            ("OPENAI_API_KEY", cls.OPENAI_API_KEY),
        ]

        missing = []
        for field_name, field_value in required_fields:
            if not field_value or (isinstance(field_value, int) and field_value == 0):
                missing.append(field_name)

        if missing:
            raise ValueError(f"Missing required configuration: {', '.join(missing)}")

        return True


config = Config()
