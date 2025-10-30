# Cogs Directory

This directory contains Discord bot cogs (command extensions).

## What are Cogs?

Cogs are a way to organize your bot's commands and listeners into separate files. This makes your code more modular and easier to maintain.

## How to Use Cogs

### 1. Creating a Cog

Create a new Python file in this directory with your cog class:

```python
from discord.ext import commands

class MyCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command()
    async def mycommand(self, ctx):
        await ctx.send("Hello from my cog!")

async def setup(bot):
    await bot.add_cog(MyCog(bot))
```

### 2. Loading Cogs in bot.py

Add this code to your `bot.py` to load all cogs:

```python
import os

# Load all cogs
async def load_cogs():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py') and not filename.startswith('_'):
            await bot.load_extension(f'cogs.{filename[:-3]}')

# Add this in on_ready event or before bot.run()
@bot.event
async def setup_hook():
    await load_cogs()
```

## Example Cog

See `example_cog.py` for a working example of a cog with:
- Commands
- Event listeners
- Database access

## Best Practices

- Keep related commands together in one cog
- Use meaningful names for your cog files
- Add docstrings to describe what each cog does
- Don't forget the `setup()` function - it's required!
