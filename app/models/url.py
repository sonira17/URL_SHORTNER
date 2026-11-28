from sqlalchemy.orm import DeclarativeBase, Mapped , mapped_column, relationship
from typing import Optional
from sqlalchemy import String,Text, DateTime,func
from datetime import datetime

class Base(DeclarativeBase):
    pass

class URL(Base):
    __tablename__ ="url"
    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    short_code: Mapped[str] = mapped_column(String(10),unique=True, index=True, nullable=False)
    long_url : Mapped[str] = mapped_column(Text,nullable=False)
    # server default - tells the postgres that at the time of url created we don't need to send created_at its deault value is sureent time 
    created_at : Mapped[datetime]=mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    expires_at: Mapped[Optional[datetime]]=mapped_column(DateTime(timezone=True), nullable=True)
    click_count: Mapped[int] = mapped_column(default=0,nullable=False)

