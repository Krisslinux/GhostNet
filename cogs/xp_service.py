"""XP service for GhostNet."""

from __future__ import annotations

from models.player import Player


LEVEL_REQUIREMENTS = {
    1: 0,
    2: 100,
    3: 250,
    4: 450,
    5: 700,
    6: 1000,
    7: 1350,
    8: 1750,
    9: 2200,
    10: 2700,
}


async def add_xp(player: Player, amount: int) -> bool:
    """Add XP to a player and level them up if necessary."""

    if amount <= 0:
        return False

    player.xp += amount

    leveled_up = False

    while True:
        next_level = player.level + 1

        required = LEVEL_REQUIREMENTS.get(next_level)

        if required is None:
            break

        if player.xp < required:
            break

        player.level += 1
        leveled_up = True

    return leveled_up


def xp_to_next_level(player: Player) -> int:
    """Return the XP needed to reach the next level."""

    next_level = player.level + 1

    required = LEVEL_REQUIREMENTS.get(next_level)

    if required is None:
        return 0

    return max(required - player.xp, 0)


def current_level_progress(player: Player) -> tuple[int, int]:
    """Return XP progress within the current level."""

    current_required = LEVEL_REQUIREMENTS.get(player.level, 0)

    next_required = LEVEL_REQUIREMENTS.get(player.level + 1)

    if next_required is None:
        return (0, 0)

    progress = player.xp - current_required
    total = next_required - current_required

    return (progress, total)
