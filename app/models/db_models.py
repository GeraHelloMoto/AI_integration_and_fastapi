from sqlalchemy import Column, Integer, String, DateTime, JSON, Date, func
from sqlalchemy.orm import declarative_base
from datetime import datetime, timezone


Base = declarative_base()

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    ip = Column(String, nullable=False)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    comment = Column(String, nullable=False)
    ai_sentiment = Column(String, nullable=True)
    ai_category = Column(String, nullable=True)
    ai_reply = Column(String, nullable=True)

class Metrics(Base):    
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    event_date = Column(Date, default=func.current_date())
    hour = Column(Integer, default=func.extract('hour', func.now()))  
    category = Column(String, nullable=True)  
    count = Column(Integer, default=1)

    
    __table_args__ = ()