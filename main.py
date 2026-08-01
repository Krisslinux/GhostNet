"""GhostNet entry point."""

from __future__ import annotations

import discord
from discord.ext import commands

from config import CONFIG
from database.database import init_database


class GhostNet(commands.Bot):
    """Main GhostNet bot."""

    def __init__(self) -> None:
        intents = discord.Intents.default()

        super().__init__(
            command_prefix="!",
            intents=intents,
            help_command=None,
        )

    async def setup_hook(self) -> None:
        # Initialize the database
        await init_database()

        # Load cogs
        await self.load_extension("cogs.profile")

        # Sync commands only to your development server
        guild = discord.Object(id=CONFIG.GUILD_ID)

        self.tree.copy_global_to(guild=guild)

        synced = await self.tree.sync(guild=guild)

        print(f"Synced {len(synced)} guild command(s).")
        print("Setup complete.")

    async def on_ready(self) -> None:
        assert self.user is not None

        print("=" * 40)
        print(f"Logged in as {self.user}")
        print(f"Bot ID: {self.user.id}")
        print("=" * 40)


bot = GhostNet()

bot.run(CONFIG.TOKEN)
