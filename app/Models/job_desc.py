from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.DB.base import Base

class job_desc(Base):
    __tablename__ = "job_desc"

    id = Column(Integer, primary_key=True, index=True)
    job = Column(Text, nullable=False)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())