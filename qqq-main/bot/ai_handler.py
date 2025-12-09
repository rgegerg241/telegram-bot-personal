"""OpenAI API integration and response generation."""

import logging
from typing import List, Dict, Optional
from openai import AsyncOpenAI
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

from .config import config
from .history import history_manager

logger = logging.getLogger(__name__)


class AIHandler:
    """Handles AI-powered response generation using OpenAI API."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.OPENAI_MODEL
        self.max_tokens = config.OPENAI_MAX_TOKENS
        self.temperature = config.OPENAI_TEMPERATURE

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type(Exception)
    )
    async def generate_response(
        self,
        chat_id: int,
        user_message: str,
        system_prompt: Optional[str] = None
    ) -> str:
        """Generate a response using OpenAI API with conversation history."""
        try:
            messages = []

            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            else:
                default_prompt = (
                    "You are a helpful and friendly assistant. "
                    "Respond naturally and conversationally, as a human would. "
                    "Keep your responses concise and engaging."
                )
                messages.append({"role": "system", "content": default_prompt})

            history = await history_manager.get_recent_messages(chat_id)
            messages.extend(history)

            messages.append({"role": "user", "content": user_message})

            logger.info(f"Generating response for chat {chat_id}")

            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )

            assistant_message = response.choices[0].message.content.strip()

            logger.info(f"Generated response for chat {chat_id}: {assistant_message[:50]}...")

            return assistant_message

        except Exception as e:
            logger.error(f"Error generating response: {e}", exc_info=True)
            raise

    async def summarize_conversation(self, chat_id: int) -> str:
        """Generate a summary of the conversation history."""
        try:
            history = await history_manager.get_recent_messages(chat_id, limit=50)

            if not history:
                return "No conversation history available."

            conversation_text = "\n".join([
                f"{msg['role']}: {msg['content']}"
                for msg in history
            ])

            messages = [
                {
                    "role": "system",
                    "content": "Summarize the following conversation concisely."
                },
                {
                    "role": "user",
                    "content": conversation_text
                }
            ]

            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=200,
                temperature=0.5
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"Error summarizing conversation: {e}", exc_info=True)
            return "Failed to generate summary."


ai_handler = AIHandler()
