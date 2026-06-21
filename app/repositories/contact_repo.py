import logging
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.db_models import Contact

logger = logging.getLogger("app")

class ContactRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def save(self, contact_data: dict, ai_result: dict | None = None):
        contact = Contact(
            ip=contact_data.get("ip", "unknown"),
            name=contact_data["name"],
            email=contact_data["email"],
            phone=contact_data["phone"],
            comment=contact_data["comment"],
            ai_sentiment=ai_result.get("sentiment") if ai_result else None,
            ai_category=ai_result.get("category") if ai_result else None,
            ai_reply=ai_result.get("reply_suggestion") if ai_result else None,
        )
        self.db.add(contact)
        await self.db.commit()
        logger.info(f"✅ Контакт сохранён в БД: {contact_data['email']}")