from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from bson import ObjectId

from app.db import get_collection
from app.models import PositionOut
from app.services.ais import capture_positions

router = APIRouter()


def _normalize_doc(doc: dict) -> dict:
    if doc is None:
        return doc
    if isinstance(doc.get("_id"), ObjectId):
        doc["_id"] = str(doc["_id"])
    return doc


@router.post("/capture", response_model=dict)
async def capture(count: int = Query(default=10, ge=1, le=100)):
    positions = await capture_positions(count=count)
    if not positions:
        raise HTTPException(status_code=502, detail="No se recibieron datos")

    collection = get_collection()
    docs = [jsonable_encoder(p) for p in positions]
    result = await collection.insert_many(docs)

    return {
        "inserted": len(result.inserted_ids),
        "last_timestamp": positions[-1].timestamp,
    }


@router.get("/ships/latest", response_model=List[PositionOut])
async def latest(limit: int = Query(default=200, ge=1, le=1000)):
    collection = get_collection()

    pipeline = [
        {"$sort": {"timestamp": -1}},
        {"$group": {"_id": "$mmsi", "doc": {"$first": "$$ROOT"}}},
        {"$replaceRoot": {"newRoot": "$doc"}},
        {"$sort": {"timestamp": -1}},
        {"$limit": limit},
    ]

    cursor = collection.aggregate(pipeline)
    docs = [_normalize_doc(doc) async for doc in cursor]
    return docs


@router.get("/ships/{mmsi}", response_model=List[PositionOut])
async def history(mmsi: int, limit: int = Query(default=100, ge=1, le=1000)):
    collection = get_collection()
    cursor = collection.find({"mmsi": mmsi}).sort("timestamp", -1).limit(limit)
    docs = [_normalize_doc(doc) async for doc in cursor]
    return docs


@router.get("/health", response_model=dict)
async def health():
    return {"status": "ok", "time": datetime.utcnow()}
