from sqlalchemy import Column, BigInteger, String, DateTime
from datetime import datetime
from .database import Base


class URL(Base):
    __tablename__ = "urls"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    short_code = Column(String(10), unique=True, index=True)
    long_url = Column(String, nullable=False)
    click_count = Column(BigInteger, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)