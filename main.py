# main.py
import discord
from discord.ext import commands

from config import TOKEN, QUEUE_CHANNEL_ID
from systems.queue_manager import QueueState
from views.queue_view import QueueView
from utils.embeds import build_queue_embed

from database.db import init_db
from commands.queue_cmd import QueueCommands

intents = discord.Intents.default()
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

queue_state = QueueState()

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

    channel = bot.get_channel(QUEUE_CHANNEL_ID)
    if not channel:
        print("Queue channel not found.")
        return

    embed = build_queue_embed(queue_state.players, queue_state.testers)
    view = QueueView(queue_state)

    # Try to recreate embed
    message = await channel.send(
        content="@here <@&1454262532817817782> <@&1454262378308046879> <@&1454262451075027006>",
        embed=embed,
        view=view
    )

    queue_state.message_id = message.id

    try:
        await message.pin()
    except discord.Forbidden:
        print("Missing permission to pin message.")

async def setup_hook():
    init_db()
    bot.tree.add_command(QueueCommands(bot))
    await bot.tree.sync()

bot.run(TOKEN)
