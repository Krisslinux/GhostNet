"""Player service."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.player import Player


async def get_or_create_player(
    session: AsyncSession,
    discord_id: int,
    username: str,
) -> Player:
    """Return an existing player or create a new one."""

    result = await session.execute(
        select(Player).where(Player.discord_id == discord_id)
    )

    player = result.scalar_one_or_none()

    if player:
        return player

    player = Player(
        discord_id=discord_id,
        username=username,
    )

    session.add(player)
    await session.commit()
    await session.refresh(player)

    return player
