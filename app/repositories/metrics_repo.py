import logging
from datetime import date, datetime
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.db_models import Metrics

logger = logging.getLogger("app")

class MetricsRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def increment(self, category: str | None = None):       
        now = datetime.now()
        metric = Metrics(
            event_date=date.today(),
            hour=now.hour,
            category=category
        )
        self.db.add(metric)
        await self.db.commit()
        logger.debug(f"Метрика добавлена: category={category}")

    async def get_metrics(self) -> dict:       
        total_query = select(func.count()).select_from(Metrics)
        total_res = await self.db.execute(total_query)
        total = total_res.scalar() or 0
       
        by_day_query = (
            select(Metrics.event_date, func.count())
            .group_by(Metrics.event_date)
            .order_by(Metrics.event_date)
        )
        by_day_res = await self.db.execute(by_day_query)
        by_day = {str(row[0]): row[1] for row in by_day_res.fetchall()}
        
        by_hour_query = (
            select(Metrics.hour, func.count())
            .group_by(Metrics.hour)
            .order_by(Metrics.hour)
        )
        by_hour_res = await self.db.execute(by_hour_query)
        by_hour = {str(row[0]): row[1] for row in by_hour_res.fetchall()}
      
        by_cat_query = (
            select(Metrics.category, func.count())
            .where(Metrics.category.isnot(None))
            .group_by(Metrics.category)
        )
        by_cat_res = await self.db.execute(by_cat_query)
        by_category = {row[0]: row[1] for row in by_cat_res.fetchall()}

        return {
            "total": total,
            "by_day": by_day,
            "by_hour": by_hour,
            "by_category": by_category
        }