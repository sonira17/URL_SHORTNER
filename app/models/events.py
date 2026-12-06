from sqlalchemy import String , DateTime , func
from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped , mapped_column
from app.database.base import Base

class Events(Base):
    __tablename__="events"
    event_id: Mapped[str]= mapped_column(String, primary_key=True, nullable=False)
    created_at : Mapped[datetime]=mapped_column(DateTime, server_default=func.now(), nullable=False)