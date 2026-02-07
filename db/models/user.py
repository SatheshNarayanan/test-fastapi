from datetime import datetime
from sqlalchemy import Column, Integer, Text, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from db.base_class import Base

class User(Base):
    id = Column(Integer, primary_key=True)
    name=Column(String, nullable=False)
    email=Column(String, nullable=False, unique=True, index=True)
    phoneno=Column(String, nullable=True)
    password=Column(String, nullable=False)
    roles=relationship("Role",back_populates="users")
    # created_at=Column(DateTime, default=datetime.now),
    is_active=Column(Boolean,default=True)