from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.DB.base import Base

class EmailLead(Base):
    __tablename__ = "secondary_leads"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    email = Column(String(255), unique=True, nullable=False)
    designation = Column(String(255))
    company = Column(String(255))
    status = Column(String(50), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())