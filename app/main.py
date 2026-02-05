from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient

from app.config import settings
from app.db import mongo, get_collection
from app.routes import router


app = FastAPI(title="Vessel Tracker Backend", version="1.0.0")


@app.on_event("startup")
async def startup():
    mongo.client = AsyncIOMotorClient(settings.mongodb_uri)
    collection = get_collection()
    await collection.create_index([("mmsi", 1), ("timestamp", -1)])
    await collection.create_index("timestamp")


@app.on_event("shutdown")
async def shutdown():
    if mongo.client is not None:
        mongo.client.close()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_allow_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")
