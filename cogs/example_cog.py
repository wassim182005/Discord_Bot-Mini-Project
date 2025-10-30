"""
Example Cog for Discord Bot
This demonstrates how to organize commands into separate files (cogs)
"""
from discord.ext import commands
import discord


class ExampleCog(commands.Cog):
    """Example commands cog"""
    
    def __init__(self, bot):
        self.bot = bot
        self.db = bot.db if hasattr(bot, 'db') else None
    
    @commands.command(name='hello')
    async def hello(self, ctx):
        """Say hello to the bot"""
        await ctx.send(f'Hello {ctx.author.mention}! 👋')
    
    @commands.command(name='echo')
    async def echo(self, ctx, *, message: str):
        """Echo a message"""
        await ctx.send(message)
    
    @commands.command(name='roll')
    async def roll(self, ctx, sides: int = 6):
        """Roll a dice"""
        import random
        result = random.randint(1, sides)
        await ctx.send(f'🎲 You rolled a {result}!')
    
    @commands.Cog.listener()
    async def on_message(self, message):
        """Event listener example"""
        # Don't respond to bot messages
        if message.author.bot:
            return
        
        # Example: React to messages containing "hello"
        if 'hello' in message.content.lower() and not message.content.startswith('!'):
            await message.add_reaction('👋')


# Setup function required for loading the cog
async def setup(bot):
    await bot.add_cog(ExampleCog(bot))
