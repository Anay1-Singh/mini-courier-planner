"""Dijkstra shortest paths using a hand-written O(V^2 + E) implementation."""
from __future__ import annotations
from typing import Mapping

def dijkstra(graph: Mapping[str, Mapping[str, float]], source: str) -> tuple[dict[str, float], dict[str, str | None]]:
    if source not in graph:
        raise ValueError(f"Unknown source location: {source}")
    nodes = set(graph)
    for u, edges in graph.items():
        for v, weight in edges.items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge distances.")
            nodes.add(v)
    distance = {n: float("inf") for n in nodes}; previous: dict[str, str | None] = {n: None for n in nodes}
    distance[source] = 0.0; pending = set(nodes)
    while pending:
        current = min(pending, key=lambda n: distance[n])
        if distance[current] == float("inf"):
            break
        pending.remove(current)
        for neighbor, weight in graph.get(current, {}).items():
            candidate = distance[current] + float(weight)
            if candidate < distance[neighbor]:
                distance[neighbor] = candidate; previous[neighbor] = current
    return distance, previous

def reconstruct_path(previous: Mapping[str, str | None], source: str, target: str) -> list[str]:
    if target not in previous:
        return []
    path: list[str] = []; current: str | None = target
    while current is not None:
        path.append(current)
        if current == source: break
        current = previous.get(current)
    return list(reversed(path)) if path and path[-1] == source else []
