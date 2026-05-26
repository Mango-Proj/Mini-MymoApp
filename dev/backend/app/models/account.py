from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class Account(Base):
    __tablename__ = "accounts"

    id       = Column(Integer, primary_key=True, index=True)
    name     = Column(String, nullable=False)
    email    = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    phone    = Column(String, nullable=True)
    gender   = Column(String, nullable=True)
    isstaff  = Column(Boolean, default=False)
    isadmin  = Column(Boolean, default=False)
    created  = Column(Integer, nullable=False)
    modified = Column(Integer, default=0)

    memos = relationship("Memo", back_populates="owner", cascade="all, delete-orphan")
