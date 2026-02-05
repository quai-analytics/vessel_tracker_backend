from motor.motor_asyncio import AsyncIOMotorClient

from app.config import settings


class Mongo:
    client: AsyncIOMotorClient | None = None


mongo = Mongo()


def get_collection():
    if mongo.client is None:
        raise RuntimeError("Mongo client not initialized")
    return mongo.client[settings.mongodb_db][settings.mongodb_collection]
