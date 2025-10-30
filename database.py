"""
MongoDB Database Handler for Discord Bot
"""
import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


class Database:
    """Handle MongoDB connections and operations"""
    
    def __init__(self, mongo_uri=None, db_name=None):
        """
        Initialize MongoDB connection
        
        Args:
            mongo_uri: MongoDB connection string
            db_name: Database name
        """
        self.mongo_uri = mongo_uri or os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
        self.db_name = db_name or os.getenv('MONGO_DB_NAME', 'discord_bot')
        self.client = None
        self.db = None
        
    def connect(self):
        """Establish connection to MongoDB"""
        try:
            self.client = MongoClient(self.mongo_uri)
            # Test connection
            self.client.admin.command('ping')
            self.db = self.client[self.db_name]
            print(f"✓ Connected to MongoDB: {self.db_name}")
            return True
        except ConnectionFailure as e:
            print(f"✗ Failed to connect to MongoDB: {e}")
            return False
    
    def close(self):
        """Close MongoDB connection"""
        if self.client:
            self.client.close()
            print("✓ MongoDB connection closed")
    
    # User Operations
    def get_user(self, user_id):
        """Get user data from database"""
        if not self.db:
            return None
        return self.db.users.find_one({"user_id": user_id})
    
    def create_user(self, user_id, username):
        """Create a new user in database"""
        if not self.db:
            return None
        user_data = {
            "user_id": user_id,
            "username": username,
            "points": 0
        }
        result = self.db.users.insert_one(user_data)
        return result.inserted_id
    
    def update_user_points(self, user_id, points):
        """Update user points"""
        if not self.db:
            return None
        result = self.db.users.update_one(
            {"user_id": user_id},
            {"$inc": {"points": points}}
        )
        return result.modified_count
    
    # Server/Guild Operations
    def get_guild(self, guild_id):
        """Get guild data from database"""
        if not self.db:
            return None
        return self.db.guilds.find_one({"guild_id": guild_id})
    
    def create_guild(self, guild_id, guild_name):
        """Create a new guild in database"""
        if not self.db:
            return None
        guild_data = {
            "guild_id": guild_id,
            "guild_name": guild_name,
            "prefix": "!"
        }
        result = self.db.guilds.insert_one(guild_data)
        return result.inserted_id
    
    def update_guild_prefix(self, guild_id, prefix):
        """Update guild command prefix"""
        if not self.db:
            return None
        result = self.db.guilds.update_one(
            {"guild_id": guild_id},
            {"$set": {"prefix": prefix}}
        )
        return result.modified_count
