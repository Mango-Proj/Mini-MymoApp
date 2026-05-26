from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class Memo(Base):
    __tablename__ = "memos"

    id      = Column(Integer, primary_key=True, index=True)
    subject = Column(String, nullable=False)
    content = Column(String, nullable=True)
    type    = Column(String, nullable=False)
    year    = Column(Integer, nullable=False)
    month   = Column(Integer, nullable=False)
    day     = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)

    owner = relationship("Account", back_populates="memos")
