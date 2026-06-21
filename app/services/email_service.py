import logging
from app.config import settings

logger = logging.getLogger("app")

class EmailService:
    async def send_notifications(self, contact_data: dict, ai_result: dict | None = None):
        owner_subject = f"Новое обращение от {contact_data['name']}"
        owner_body = (
            f"Имя: {contact_data['name']}\n"
            f"Телефон: {contact_data['phone']}\n"
            f"Email: {contact_data['email']}\n"
            f"Комментарий: {contact_data['comment']}\n"
        )
        if ai_result:
            owner_body += (
                f"\nAI анализ:\n"
                f"Тональность: {ai_result.get('sentiment')}\n"
                f"Категория: {ai_result.get('category')}\n"
                f"Предложенный ответ: {ai_result.get('reply_suggestion')}\n"
            )

        user_subject = "Ваше обращение получено"
        user_body = (
            f"Здравствуйте, {contact_data['name']}!\n\n"
            f"Мы получили ваше сообщение и скоро ответим.\n"
        )
        if ai_result and ai_result.get("reply_suggestion"):
            user_body += f"\nПредварительный ответ:\n{ai_result['reply_suggestion']}\n"

        
        logger.info(f"=== Отправка письма владельцу ({settings.OWNER_EMAIL}) ===\n{owner_subject}\n{owner_body}")
        logger.info(f"=== Отправка письма пользователю ({contact_data['email']}) ===\n{user_subject}\n{user_body}")

        return True