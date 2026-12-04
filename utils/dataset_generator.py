"""Deterministic sample parcel and road-network data."""
from __future__ import annotations
import random
from datetime import date, timedelta

LOCATIONS = ["North Hub", "East Market", "West Park", "South Gate", "Central Mall", "Lake View", "Tech Campus", "Old Town"]

def sample_parcels(count: int = 20, seed: int = 42) -> list[dict]:
    rng = random.Random(seed); today = date.today()
    return [{"parcel_id": f"P{i+1:03}", "customer": f"Customer {i+1}", "weight": round(rng.uniform(.4, 8), 2),
             "priority": rng.randint(1, 10), "deadline": (today + timedelta(days=rng.randint(1, 14))).isoformat(),
             "destination": LOCATIONS[i % len(LOCATIONS)]} for i in range(count)]

def sample_graph() -> dict[str, dict[str, float]]:
    edges = [("Warehouse", "North Hub", 4), ("Warehouse", "East Market", 6), ("Warehouse", "West Park", 5),
             ("North Hub", "East Market", 3), ("North Hub", "Central Mall", 4), ("East Market", "Central Mall", 2),
             ("East Market", "South Gate", 5), ("West Park", "South Gate", 4), ("West Park", "Lake View", 3),
             ("South Gate", "Lake View", 2), ("South Gate", "Tech Campus", 6), ("Central Mall", "Tech Campus", 3),
             ("Central Mall", "Old Town", 5), ("Lake View", "Old Town", 4), ("Tech Campus", "Old Town", 2)]
    graph: dict[str, dict[str, float]] = {}
    for a,b,w in edges:
        graph.setdefault(a, {})[b] = w; graph.setdefault(b, {})[a] = w
    return graph
