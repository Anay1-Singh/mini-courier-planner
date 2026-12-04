"""0/1 knapsack solved with a manually built dynamic-programming table."""
from __future__ import annotations
from array import array
from typing import Any

def knapsack_01(parcels: list[dict[str, Any]], capacity: int) -> dict[str, Any]:
    """Maximize priority under a capacity in kg, discretized to 0.01 kg."""
    if capacity < 0:
        raise ValueError("Capacity must be non-negative.")
    scale = 100
    cap = int(round(capacity * scale))
    weights = [int(round(float(p["weight"]) * scale)) for p in parcels]
    if any(w < 0 for w in weights):
        raise ValueError("Parcel weights must be non-negative.")
    values = [int(round(float(p["priority"]))) for p in parcels]
    if any(v < 0 for v in values):
        raise ValueError("Priority scores must be non-negative.")
    # Packed unsigned integers keep the O(nW) table practical for the 1,000-row demo.
    dp = [array("Q", [0]) * (cap + 1) for _ in range(len(parcels) + 1)]
    for i, (weight, value) in enumerate(zip(weights, values), 1):
        for c in range(cap + 1):
            dp[i][c] = dp[i-1][c]
            if weight <= c:
                dp[i][c] = max(dp[i][c], value + dp[i-1][c-weight])
    chosen: list[int] = []
    c = cap
    for i in range(len(parcels), 0, -1):
        if dp[i][c] != dp[i-1][c]:
            chosen.append(i-1); c -= weights[i-1]
    chosen.reverse()
    chosen_set = set(chosen)
    selected = [p for i, p in enumerate(parcels) if i in chosen_set]
    used = sum(float(p["weight"]) for p in selected)
    return {"selected": selected, "unselected": [p for i,p in enumerate(parcels) if i not in chosen_set],
            "total_weight": used, "remaining_capacity": max(0.0, capacity-used),
            "total_priority": sum(int(round(float(p["priority"]))) for p in selected),
            "utilization": used / capacity * 100 if capacity else 0.0,
            "dp_table": dp if len(parcels) <= 15 and cap <= 100 else None}
