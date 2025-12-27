# utils/logs.py
import discord
from datetime import datetime
from config import LOG_CHANNEL_ID

async def log_action(bot, title, description):
    channel = bot.get_channel(LOG_CHANNEL_ID)
    if not channel:
        return

    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.blurple(),
        timestamp=datetime.utcnow()
    )

    await channel.send(embed=embed)
