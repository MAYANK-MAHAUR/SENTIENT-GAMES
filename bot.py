import os
import asyncio
import discord
import random
import sqlite3
import json
import numpy as np
from discord.ext import commands
from openai import OpenAI
from dotenv import load_dotenv
import wavelink

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD = os.getenv('DISCORD_GUILD')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.dm_messages = True
intents.presences = True
intents.guilds = True
intents.message_content = True
intents.guild_messages = True

bot = commands.Bot(command_prefix="!", intents=intents, case_insensitive=True)



ALLOWED_ROLES = ["Admin", "Moderator"]




@bot.event
async def on_ready():
    guild = discord.utils.get(bot.guilds, name=GUILD)
    await bot.tree.sync()
    print(
        f'{bot.user} is connected to the following guild:\n'
        f'{guild.name}(id: {guild.id})')

    print(f"Bot is Working as {bot.user}")




@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingAnyRole):
        await ctx.send(f"❌ You don't have the necessary roles to use this command. You need one of: {', '.join(ALLOWED_ROLES)}.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Missing arguments. Please check the command usage. Example: `{ctx.command.help}`")
    else:
        print(f"An error occurred: {error}")


async def load_cogs():
    await bot.load_extension("cogs.games.GUESS_THE_NUMBER")
    await bot.load_extension("cogs.games.TRIVIA")
    await bot.load_extension("cogs.games.R-P-S")
    await bot.load_extension("cogs.games.scramble_words")
    await bot.load_extension("cogs.games.Lyrics_Guess")
    await bot.load_extension("cogs.games.emoji_guess")
  
    await bot.load_extension("Utilities.Leaderboard")
    await bot.load_extension("Utilities.leaderboardreset_cmd")

async def main():
    await load_cogs()
    await bot.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(main())