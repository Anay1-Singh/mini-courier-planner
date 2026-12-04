"""Nearest-neighbor tour approximation over precomputed shortest paths."""
from __future__ import annotations
from typing import Mapping

def nearest_neighbor_tour(start: str, destinations: list[str], distances: Mapping[str, Mapping[str, float]]) -> dict:
    """Greedily visit the closest remaining reachable destination and return to start."""
    remaining = list(dict.fromkeys(d for d in destinations if d != start)); route = [start]; total = 0.0; current = start
    while remaining:
        reachable = [(float(distances.get(current, {}).get(d, float("inf"))), d) for d in remaining]
        cost, nxt = min(reachable, default=(float("inf"), ""))
        if cost == float("inf"):
            return {"route": route, "distance": total, "unreachable": remaining}
        route.append(nxt); total += cost; current = nxt; remaining.remove(nxt)
    back = float(distances.get(current, {}).get(start, float("inf")))
    if back == float("inf"):
        return {"route": route, "distance": total, "unreachable": [start]}
    route.append(start); total += back
    return {"route": route, "distance": total, "unreachable": []}
