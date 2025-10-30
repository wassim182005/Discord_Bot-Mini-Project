"""
Discord Bot with MongoDB Integration
A simple template for creating Discord bots with database support
"""
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from database import Database

# Load environment variables
load_dotenv()

# Bot Configuration
TOKEN = os.getenv('DISCORD_TOKEN')
PREFIX = os.getenv('COMMAND_PREFIX', '!')
MONGO_URI = os.getenv('MONGO_URI')
MONGO_DB_NAME = os.getenv('MONGO_DB_NAME')

# Bot Setup
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents)
db = Database(MONGO_URI, MONGO_DB_NAME)


@bot.event
async def on_ready():
    """Event: Bot is ready"""
    print(f'✓ Logged in as {bot.user.name} (ID: {bot.user.id})')
    print(f'✓ Connected to {len(bot.guilds)} guilds')
    
    # Connect to database
    db.connect()
    
    # Set bot status
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name=f"{PREFIX}help"
        )
    )
    print('✓ Bot is ready!')


@bot.event
async def on_guild_join(guild):
    """Event: Bot joins a new guild"""
    print(f'✓ Joined guild: {guild.name} (ID: {guild.id})')
    # Create guild entry in database
    db.create_guild(guild.id, guild.name)


@bot.event
async def on_member_join(member):
    """Event: New member joins"""
    # Create user entry in database
    db.create_user(member.id, member.name)


# Basic Commands
@bot.command(name='ping')
async def ping(ctx):
    """Check bot latency"""
    latency = round(bot.latency * 1000)
    await ctx.send(f'🏓 Pong! Latency: {latency}ms')


@bot.command(name='info')
async def info(ctx):
    """Display bot information"""
    embed = discord.Embed(
        title="Bot Information",
        description="A simple Discord bot with MongoDB integration",
        color=discord.Color.blue()
    )
    embed.add_field(name="Servers", value=len(bot.guilds), inline=True)
    embed.add_field(name="Users", value=len(bot.users), inline=True)
    embed.add_field(name="Prefix", value=PREFIX, inline=True)
    embed.set_footer(text=f"Requested by {ctx.author.name}")
    await ctx.send(embed=embed)


@bot.command(name='userinfo')
async def userinfo(ctx, member: discord.Member = None):
    """Display user information"""
    member = member or ctx.author
    
    # Get user from database
    user_data = db.get_user(member.id)
    if not user_data:
        # Create user if not exists
        db.create_user(member.id, member.name)
        user_data = db.get_user(member.id)
    
    embed = discord.Embed(
        title=f"User Info: {member.name}",
        color=member.color
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="ID", value=member.id, inline=True)
    embed.add_field(name="Joined", value=member.joined_at.strftime("%Y-%m-%d"), inline=True)
    embed.add_field(name="Points", value=user_data.get('points', 0), inline=True)
    await ctx.send(embed=embed)


@bot.command(name='addpoints')
@commands.has_permissions(administrator=True)
async def addpoints(ctx, member: discord.Member, points: int):
    """Add points to a user (Admin only)"""
    # Ensure user exists in database
    user_data = db.get_user(member.id)
    if not user_data:
        db.create_user(member.id, member.name)
    
    # Update points
    db.update_user_points(member.id, points)
    await ctx.send(f'✓ Added {points} points to {member.mention}')


@bot.command(name='leaderboard', aliases=['lb', 'top'])
async def leaderboard(ctx):
    """Display top users by points"""
    if not db.db:
        await ctx.send('❌ Database not connected!')
        return
    
    # Get top 10 users
    top_users = db.db.users.find().sort("points", -1).limit(10)
    
    embed = discord.Embed(
        title="🏆 Leaderboard",
        description="Top users by points",
        color=discord.Color.gold()
    )
    
    rank = 1
    for user in top_users:
        user_obj = bot.get_user(user['user_id'])
        username = user_obj.name if user_obj else user.get('username', 'Unknown')
        embed.add_field(
            name=f"#{rank} {username}",
            value=f"{user.get('points', 0)} points",
            inline=False
        )
        rank += 1
    
    if rank == 1:
        embed.description = "No users found in database"
    
    await ctx.send(embed=embed)


@bot.command(name='serverinfo')
async def serverinfo(ctx):
    """Display server information"""
    guild = ctx.guild
    
    # Get guild from database
    guild_data = db.get_guild(guild.id)
    if not guild_data:
        db.create_guild(guild.id, guild.name)
        guild_data = db.get_guild(guild.id)
    
    embed = discord.Embed(
        title=f"Server Info: {guild.name}",
        color=discord.Color.purple()
    )
    embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
    embed.add_field(name="ID", value=guild.id, inline=True)
    embed.add_field(name="Owner", value=guild.owner.mention, inline=True)
    embed.add_field(name="Members", value=guild.member_count, inline=True)
    embed.add_field(name="Created", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)
    embed.add_field(name="Prefix", value=guild_data.get('prefix', PREFIX), inline=True)
    await ctx.send(embed=embed)


# Error Handling
@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f'❌ Missing required argument: {error.param.name}')
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send('❌ You do not have permission to use this command!')
    elif isinstance(error, commands.CommandNotFound):
        pass  # Ignore command not found errors
    else:
        print(f'Error: {error}')


# Cleanup on shutdown
@bot.event
async def on_disconnect():
    """Event: Bot disconnecting"""
    db.close()


# Run the bot
if __name__ == '__main__':
    if not TOKEN:
        print("❌ Error: DISCORD_TOKEN not found in environment variables!")
        print("Please create a .env file based on .env.example")
    else:
        try:
            bot.run(TOKEN)
        except Exception as e:
            print(f"❌ Error starting bot: {e}")
            db.close()
