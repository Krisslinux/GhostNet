"""Profile commands."""

from __future__ import annotations

import discord
from discord import app_commands
from discord.ext import commands

from database.database import SessionLocal
from services.player_service import get_or_create_player
from services.xp_service import (
    add_xp,
    xp_to_next_level,
    current_level_progress,
)


class Profile(commands.Cog):
    """Profile commands."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(
        name="profile",
        description="View your GhostNet profile.",
    )
    async def profile(
        self,
        interaction: discord.Interaction,
    ) -> None:

        await interaction.response.defer(thinking=True)

        async with SessionLocal() as session:

            player = await get_or_create_player(
                session,
                interaction.user.id,
                interaction.user.display_name,
            )

            leveled_up = await add_xp(player, 10)

            await session.commit()

            current_xp, total_xp = current_level_progress(player)
            remaining = xp_to_next_level(player)

        embed = discord.Embed(
            title="👤 GhostNet Profile",
            color=discord.Color.green(),
        )

        embed.add_field(
            name="🎖 Rank",
            value=player.rank,
            inline=True,
        )

        embed.add_field(
            name="⭐ Level",
            value=str(player.level),
            inline=True,
        )

        embed.add_field(
            name="✨ Total XP",
            value=str(player.xp),
            inline=True,
        )

        embed.add_field(
            name="📊 Level Progress",
            value=f"{current_xp}/{total_xp}",
            inline=False,
        )

        embed.add_field(
            name="🎯 XP Until Next Level",
            value=str(remaining),
            inline=False,
        )

        embed.add_field(
            name="💰 Crypto",
            value=f"{player.crypto:,}",
            inline=False,
        )

        if leveled_up:
            embed.add_field(
                name="🎉 Level Up!",
                value=f"You reached **Level {player.level}**!",
                inline=False,
            )

        embed.set_thumbnail(
            url=interaction.user.display_avatar.url,
        )

        embed.set_footer(
            text=f"Operator: {interaction.user.display_name}",
        )

        await interaction.followup.send(embed=embed)


async def setup(bot: commands.Bot) -> None:
    """Load the Profile cog."""

    await bot.add_cog(Profile(bot))
