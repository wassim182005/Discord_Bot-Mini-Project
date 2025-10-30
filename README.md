# Discord Bot Template with MongoDB

A simple and clean Discord bot template using Python (discord.py) and MongoDB. Perfect for beginners or as a starting point for your Discord bot projects.

## Features

- ✅ Clean and organized code structure
- ✅ MongoDB integration for data persistence
- ✅ User and server data management
- ✅ Points/leveling system example
- ✅ Leaderboard functionality
- ✅ Error handling
- ✅ Environment-based configuration
- ✅ Docker support for MongoDB

## Prerequisites

- Python 3.8 or higher
- MongoDB (local installation or Docker)
- Discord Bot Token ([How to get one](https://discord.com/developers/applications))

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/wassim182005/Discord_Bot-Mini-Project.git
cd Discord_Bot-Mini-Project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up MongoDB

**Option A: Using Docker (Recommended)**

```bash
docker-compose up -d
```

**Option B: Local Installation**

Install MongoDB from [mongodb.com](https://www.mongodb.com/try/download/community) and ensure it's running on `localhost:27017`

### 4. Configure Environment Variables

Copy the example environment file and fill in your details:

```bash
cp .env.example .env
```

Edit `.env` and add your Discord bot token:

```env
DISCORD_TOKEN=your_discord_bot_token_here
MONGO_URI=mongodb://localhost:27017/
MONGO_DB_NAME=discord_bot
COMMAND_PREFIX=!
```

### 5. Run the Bot

```bash
python bot.py
```

## Available Commands

| Command | Description | Usage |
|---------|-------------|-------|
| `!ping` | Check bot latency | `!ping` |
| `!info` | Display bot information | `!info` |
| `!userinfo` | Display user information | `!userinfo [@user]` |
| `!serverinfo` | Display server information | `!serverinfo` |
| `!addpoints` | Add points to a user (Admin only) | `!addpoints @user 10` |
| `!leaderboard` | Show top users by points | `!leaderboard` or `!lb` |

## Project Structure

```
Discord_Bot-Mini-Project/
├── bot.py              # Main bot file with commands
├── database.py         # MongoDB connection and operations
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment variables
├── .gitignore         # Git ignore file
├── docker-compose.yml # Docker configuration for MongoDB
└── README.md          # This file
```

## Database Collections

### Users Collection
```json
{
  "user_id": 123456789,
  "username": "example_user",
  "points": 100
}
```

### Guilds Collection
```json
{
  "guild_id": 987654321,
  "guild_name": "Example Server",
  "prefix": "!"
}
```

## Customization

### Adding New Commands

Add new commands in `bot.py`:

```python
@bot.command(name='mycommand')
async def mycommand(ctx):
    """Description of your command"""
    await ctx.send('Hello!')
```

### Adding Database Operations

Add new database methods in `database.py`:

```python
def my_database_operation(self, param):
    """Your database operation"""
    if not self.db:
        return None
    return self.db.my_collection.find_one({"field": param})
```

## Bot Permissions

When inviting your bot to a server, make sure it has these permissions:
- Read Messages/View Channels
- Send Messages
- Embed Links
- Attach Files
- Read Message History
- Add Reactions

**Permission Integer:** `274877959168`

## Troubleshooting

### Bot not responding to commands
- Ensure message content intent is enabled in Discord Developer Portal
- Check that the bot has proper permissions in your server
- Verify the command prefix matches your configuration

### Database connection errors
- Ensure MongoDB is running (check with `docker ps` if using Docker)
- Verify the `MONGO_URI` in your `.env` file is correct
- Check MongoDB logs for connection issues

### Missing environment variables
- Make sure you copied `.env.example` to `.env`
- Verify all required variables are set in `.env`

## Contributing

Feel free to fork this repository and submit pull requests for any improvements!

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.

## Resources

- [Discord.py Documentation](https://discordpy.readthedocs.io/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Discord Developer Portal](https://discord.com/developers/applications)