"""Player model."""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import BigInteger, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database.database import Base


class Player(Base):
    __tablename__ = "players"

    id: Mapped[int] = mapped_column(primary_key=True)

    discord_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        index=True,
    )

    username: Mapped[str] = mapped_column(
        String(32),
    )

    level: Mapped[int] = mapped_column(
        Integer,
        default=1,
    )

    xp: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    crypto: Mapped[int] = mapped_column(
        Integer,
        default=100,
    )

    rank: Mapped[str] = mapped_column(
        String(30),
        default="Script Kiddie",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )
