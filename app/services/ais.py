import json
from datetime import datetime, timedelta
from typing import List

import numpy as np
import websockets

from app.config import settings
from app.models import PositionIn


async def capture_positions(count: int = 10) -> List[PositionIn]:
    subscribe_message = {
        "APIKey": settings.ais_stream_key,
        "BoundingBoxes": [[[-90, -180], [90, 180]]],
        "FilterMessageTypes": ["PositionReport"],
    }

    positions: List[PositionIn] = []

    async with websockets.connect("wss://stream.aisstream.io/v0/stream") as websocket:
        await websocket.send(json.dumps(subscribe_message))

        async for message_json in websocket:
            message = json.loads(message_json)
            if message.get("MessageType") != "PositionReport":
                continue

            ais_position_message = message["Message"]["PositionReport"]
            ais_message_metadata = message["MetaData"]

            ship_name = ais_message_metadata.get("ShipName", "N/A").strip()
            mmsi = int(ais_message_metadata.get("MMSI"))

            ship_types = ["Cargo", "Tanker", "Passenger", "Tug", "Fishing", "Container Ship"]
            destinations = [
                "Balboa Port",
                "Cristobal Port",
                "Manzanillo Terminal",
                "Rodman Port",
                "En route",
            ]
            np.random.seed(mmsi % (2**32 - 1))
            ship_type = np.random.choice(ship_types)
            destination = np.random.choice(destinations)
            eta = datetime.utcnow() + timedelta(hours=int(np.random.randint(1, 48)))

            latitude = ais_position_message.get("Latitude")
            longitude = ais_position_message.get("Longitude")
            if latitude is None or longitude is None:
                continue

            positions.append(
                PositionIn(
                    name=ship_name,
                    mmsi=mmsi,
                    latitude=float(latitude),
                    longitude=float(longitude),
                    speed=ais_position_message.get("Sog"),
                    timestamp=datetime.utcnow(),
                    ship_type=ship_type,
                    destination=destination,
                    eta=eta,
                )
            )

            if len(positions) >= count:
                break

    return positions
