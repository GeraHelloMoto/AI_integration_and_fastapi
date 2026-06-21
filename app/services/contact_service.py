import logging
from app.services.ai_service import AIService
from app.services.email_service import EmailService
from app.repositories.contact_repo import ContactRepository
from app.repositories.metrics_repo import MetricsRepository
from sqlalchemy.ext.asyncio import AsyncSession

logger = logging.getLogger("app")

class ContactService:
    def __init__(self, db: AsyncSession):
        self.ai_service = AIService()
        self.email_service = EmailService()
        self.contact_repo = ContactRepository(db)
        self.metrics_repo = MetricsRepository(db)

    async def process_contact(self, contact_data: dict, client_ip: str):        
        ai_result = self.ai_service.analyze_sentiment(contact_data["comment"])
       
        contact_data["ip"] = client_ip
        await self.contact_repo.save(contact_data, ai_result)
       
        category = ai_result.get("category") if ai_result else None
        await self.metrics_repo.increment(category)
    
        await self.email_service.send_notifications(contact_data, ai_result)

        return {
            "message": "Обращение успешно отправлено",
            "sentiment": ai_result.get("sentiment") if ai_result else None,
            "category": category
        }