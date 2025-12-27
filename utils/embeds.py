# utils/embeds.py
import discord
from config import MAX_PLAYERS, MAX_TESTERS

def build_queue_embed(players, testers):
    is_open = len(testers) > 0

    title = "🟢 FUTSAL QUEUE (OPEN)" if is_open else "🔴 FUTSAL QUEUE (CLOSED)"
    description = None if is_open else "Waiting for testers..."

    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.green() if is_open else discord.Color.red()
    )

    players_text = (
        "\n".join(f"{i+1}. <@{uid}>" for i, uid in enumerate(players))
        if players else "*No players in queue*"
    )

    testers_text = (
        "\n".join(f"{i+1}. <@{uid}>" for i, uid in enumerate(testers))
        if testers else "*No testers available*"
    )

    embed.add_field(
        name=f"Players ({len(players)}/{MAX_PLAYERS})",
        value=players_text,
        inline=False
    )

    embed.add_field(
        name=f"Testers ({len(testers)}/{MAX_TESTERS})",
        value=testers_text,
        inline=False
    )

    return embed
