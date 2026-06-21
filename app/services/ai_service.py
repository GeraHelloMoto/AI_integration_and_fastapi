import json
import logging
from openai import OpenAI, APIError, APITimeoutError
from app.config import settings

logger = logging.getLogger("app")

class AIService:
    def __init__(self):
        self.openai_client = None
        self.deepseek_client = None

        if settings.AI_ENABLED and settings.OPENAI_API_KEY:
            self.openai_client = OpenAI(api_key=settings.OPENAI_API_KEY)
            logger.info("✅ OpenAI клиент готов")

        if settings.DEEPSEEK_ENABLED and settings.DEEPSEEK_API_KEY:
            self.deepseek_client = OpenAI(
                base_url="https://api.deepseek.com",
                api_key=settings.DEEPSEEK_API_KEY
            )
            logger.info("✅ DeepSeek клиент готов")

    def _call_openai_compatible(self, messages: list, model: str, client: OpenAI) -> dict:       
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=200,
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content
        return json.loads(content)

    def analyze_sentiment(self, text: str) -> dict:
        system_prompt = (
            "Ты — ассистент, анализирующий обращения пользователей. "
            "Ответь строго JSON-объектом с полями: "
            "sentiment (positive/negative/neutral), "
            "category (жалоба/предложение/вопрос/благодарность/другое), "
            "reply_suggestion (краткий вежливый ответ на обращение на русском языке). "
            "Не добавляй лишнего текста, только JSON."
        )
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ]
        
        if self.openai_client:
            try:
                result = self._call_openai_compatible(messages, "gpt-3.5-turbo", self.openai_client)
                logger.info("AI анализ выполнен через OpenAI")
                return result
            except (APIError, APITimeoutError, Exception) as e:
                logger.warning(f"⚠️ OpenAI недоступен: {e}")
       
        if self.deepseek_client:
            try:
                result = self._call_openai_compatible(messages, "deepseek-chat", self.deepseek_client)
                logger.info("🤖 AI анализ выполнен через DeepSeek (Агент-Дипсик!)")
                return result
            except (APIError, APITimeoutError, Exception) as e:
                logger.warning(f"⚠️ DeepSeek недоступен: {e}")
        
        logger.warning("Все AI провайдеры недоступны, использую rule-based fallback")
        return self._fallback_analysis(text)

    def _fallback_analysis(self, text: str) -> dict:
        text_lower = text.lower()
        if any(word in text_lower for word in ["спасибо", "благодарю", "отлично", "супер"]):
            sentiment, category = "positive", "благодарность"
        elif any(word in text_lower for word in ["проблема", "ошибка", "не работает", "жалоба"]):
            sentiment, category = "negative", "жалоба"
        elif "?" in text:
            sentiment, category = "neutral", "вопрос"
        else:
            sentiment, category = "neutral", "другое"

        return {
            "sentiment": sentiment,
            "category": category,
            "reply_suggestion": "Спасибо за ваше обращение! Мы свяжемся с вами в ближайшее время."
        }