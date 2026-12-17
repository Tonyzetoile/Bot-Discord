import discord
from discord.ext import commands

class SlashCommandsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.setup_complete = False

async def setup(bot):
    await bot.add_cog(SlashCommandsCog(bot))