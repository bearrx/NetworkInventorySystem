from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String(50), nullable=False)
    mac_address = Column(String(50), nullable=False)
    hostname = Column(String(100))
    vendor = Column(String(100))
    status = Column(String(20), default="Active")
    first_seen = Column(DateTime, default=func.now())
    last_seen = Column(DateTime, default=func.now())
    