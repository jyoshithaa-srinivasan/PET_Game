from motor.motor_asyncio import AsyncIOMotorClient

from ..settings import settings

def get_mongodb_client() -> AsyncIOMotorClient:
    """Get MongoDB DB Instance"""

    return AsyncIOMotorClient(settings.MONGO_DB_URL)

