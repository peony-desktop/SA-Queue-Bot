# commands/queue_cmd.py
import discord
from discord import app_commands
from config import (
    QUEUE_CHANNEL_ID,
    TICKET_CATEGORY_ID,
    TESTER_ROLE_IDS,
    REGULATOR_ROLE_ID,
)
from database.db import get_db
from utils.logs import log_action
from systems.queue_manager import QueueManager

class QueueCommands(app_commands.Group):
    def __init__(self, bot):
        super().__init__(name="queue", description="Queue commands")
        self.bot = bot

    @app_commands.command(name="start")
    async def start_queue(self, interaction: discord.Interaction, player: discord.Member):
        tester = interaction.user

        # Permission
        if not any(r.id in TESTER_ROLE_IDS for r in tester.roles):
            await interaction.response.send_message(
                "You are not allowed to use this command.",
                ephemeral=True
            )
            return

        # Active ticket check
        with get_db() as db:
            c = db.cursor()
            c.execute(
                "SELECT 1 FROM active_tickets WHERE tester_id=? OR player_id=?",
                (tester.id, player.id)
            )
            if c.fetchone():
                await interaction.response.send_message(
                    "There is already an active ticket for this tester or player.",
                    ephemeral=True
                )
                return

        qm = QueueManager(QUEUE_CHANNEL_ID)
        players, _ = qm.load()

        if not players or players[0] != player.id:
            await interaction.response.send_message(
                "This player is not first in the queue.",
                ephemeral=True
            )
            return

        guild = interaction.guild
        category = guild.get_channel(TICKET_CATEGORY_ID)

        channel = await guild.create_text_channel(
            name=f"queue-{player.name}",
            category=category
        )

        await channel.set_permissions(player, read_messages=True, send_messages=True)
        await channel.set_permissions(tester, read_messages=True, send_messages=True)

        regulator = guild.get_role(REGULATOR_ROLE_ID)
        if regulator:
            await channel.set_permissions(regulator, read_messages=True, send_messages=True)

        # Save active ticket
        with get_db() as db:
            c = db.cursor()
            c.execute(
                "INSERT INTO active_tickets VALUES (?, ?, ?)",
                (tester.id, player.id, channel.id)
            )
            db.commit()

        # Remove player from queue
        players.pop(0)
        qm.save_players(players)

        await log_action(
            self.bot,
            "Queue Ticket Created",
            f"Tester: {tester.mention}\nPlayer: {player.mention}\nChannel: {channel.mention}"
        )

        await interaction.response.send_message(
            f"Ticket created: {channel.mention}",
            ephemeral=True
        )
