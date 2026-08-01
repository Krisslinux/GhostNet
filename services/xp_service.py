"""XP service for GhostNet."""

from __future__ import annotations

from models.player import Player


# XP required to reach each level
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
    """
    Add XP to a player.

    Returns:
        True if the player leveled up.
        False otherwise.
    """

    if amount <= 0:
        return False

    player.xp += amount

    leveled_up = False

    while True:
        next_level = player.level + 1

        required_xp = LEVEL_REQUIREMENTS.get(next_level)

        if required_xp is None:
            break

        if player.xp < required_xp:
            break

        player.level += 1
        leveled_up = True

    return leveled_up


def xp_to_next_level(player: Player) -> int:
    """
    Return the remaining XP needed for the next level.
    """

    next_level = player.level + 1

    required_xp = LEVEL_REQUIREMENTS.get(next_level)

    if required_xp is None:
        return 0

    return max(required_xp - player.xp, 0)


def current_level_progress
