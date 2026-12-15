from sqlalchemy import String, Integer, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from .db import Base
class Club(Base):
    __tablename__="clubs"
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(120),unique=True,index=True)
    short_name: Mapped[str]=mapped_column(String(40),default="")
    city: Mapped[str]=mapped_column(String(80),default="")
    players=relationship("Player",back_populates="club")
class Player(Base):
    __tablename__="players"
    id: Mapped[int]=mapped_column(primary_key=True)
    full_name: Mapped[str]=mapped_column(String(160),index=True)
    position: Mapped[str]=mapped_column(String(30),index=True)
    age: Mapped[int]=mapped_column(Integer,default=0)
    nationality: Mapped[str]=mapped_column(String(80),default="South African")
    shirt_number: Mapped[int]=mapped_column(Integer,default=0)
    club_id: Mapped[int]=mapped_column(ForeignKey("clubs.id"))
    appearances: Mapped[int]=mapped_column(Integer,default=0)
    minutes: Mapped[int]=mapped_column(Integer,default=0)
    goals: Mapped[int]=mapped_column(Integer,default=0)
    assists: Mapped[int]=mapped_column(Integer,default=0)
    yellow_cards: Mapped[int]=mapped_column(Integer,default=0)
    red_cards: Mapped[int]=mapped_column(Integer,default=0)
    shots: Mapped[int]=mapped_column(Integer,default=0)
    key_passes: Mapped[int]=mapped_column(Integer,default=0)
    tackles: Mapped[int]=mapped_column(Integer,default=0)
    interceptions: Mapped[int]=mapped_column(Integer,default=0)
    source_name: Mapped[str]=mapped_column(String(80),default="DEMO")
    source_record_id: Mapped[str]=mapped_column(String(120),default="")
    is_demo: Mapped[bool]=mapped_column(Boolean,default=True)
    updated_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    club=relationship("Club",back_populates="players")
