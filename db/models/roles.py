from datetime import datetime
from sqlalchemy import Column, Integer, Text, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from db.base_class import Base

class Role(Base):
    id = Column(Integer, primary_key=True)
    name=Column(String, nullable=False)
    description=Column(String, nullable=True)
    user_id=Column(Integer, ForeignKey("user.id"))
    user=relationship("User",back_populates="roles")
    # created_at=Column(DateTime, default=datetime.now()),
    is_active=Column(Boolean,default=False)