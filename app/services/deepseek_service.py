import httpx
from typing import Dict, Any
from app.core.exceptions import DeepSeekServiceError, APIKeyMissingError
from app.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)


class DeepSeekService:
    def __init__(self):
        self.api_key = settings.DEEPSEEK_API_KEY
        self.base_url = settings.API_BASE_URL
        self.default_model = settings.DEFAULT_MODEL

    async def generate(self, prompt: str, temperature: float = 0.7, max_tokens: int = 500) -> Dict[str, Any]:
        # ========== РЕАЛЬНЫЙ API (РАСКОММЕНТИРОВАТЬ ПРИ НАЛИЧИИ КЛЮЧА) ==========
        # if not self.api_key:
        #     raise APIKeyMissingError("DeepSeek API key is missing. Get one at platform.deepseek.com")
        #
        # url = f"{self.base_url}/chat/completions"
        # headers = {
        #     "Authorization": f"Bearer {self.api_key}",
        #     "Content-Type": "application/json"
        # }
        # payload = {
        #     "model": self.default_model,
        #     "messages": [{"role": "user", "content": prompt}],
        #     "temperature": temperature,
        #     "max_tokens": max_tokens
        # }
        #
        # async with httpx.AsyncClient(timeout=60.0) as client:
        #     try:
        #         response = await client.post(url, json=payload, headers=headers)
        #         response.raise_for_status()
        #         data = response.json()
        #         generated_text = data["choices"][0]["message"]["content"]
        #         tokens_used = data.get("usage", {}).get("total_tokens")
        #         logger.info(f"Real API: generation successful, tokens: {tokens_used}")
        #         return {
        #             "generated_text": generated_text,
        #             "model_used": self.default_model,
        #             "tokens_used": tokens_used
        #         }
        #     except httpx.HTTPStatusError as e:
        #         logger.error(f"Real API HTTP error: {e.response.text}")
        #         raise DeepSeekServiceError(f"API error: {e.response.status_code}")
        #     except Exception as e:
        #         logger.error(f"Real API error: {str(e)}")
        #         raise DeepSeekServiceError(f"Service error: {str(e)}")

        # ========== ДЕМО-РЕЖИМ (АКТИВЕН ПО УМОЛЧАНИЮ) ==========
        logger.info(f"Demo mode: received prompt: {prompt[:50]}...")

        import asyncio
        await asyncio.sleep(0.5)

        return {
            "generated_text": f"✅ Приветствие для Python-разработчика:\n\nЗдравствуйте! Рад вас приветствовать на собеседовании. Меня зовут Данил, я Python-разработчик с опытом 2 года. Вопрос к вам: {prompt[:100]}?",
            "model_used": "demo-mode",
            "tokens_used": 123
        }