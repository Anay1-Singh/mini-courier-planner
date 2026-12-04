"""Repeatable runtime observations for algorithm demonstrations."""
from __future__ import annotations
from time import perf_counter
from .dataset_generator import sample_parcels, sample_graph
from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack_01
from algorithms.dijkstra import dijkstra

def measure_performance(sizes=(10, 50, 100, 500, 1000), repeats=3) -> list[dict]:
    rows=[]; graph=sample_graph()
    for n in sizes:
        parcels=sample_parcels(n)
        for name, fn in [("Merge Sort", lambda: merge_sort(parcels, key=lambda p:p["deadline"])),
                         ("Knapsack DP", lambda: knapsack_01(parcels, 100)),
                         ("Dijkstra", lambda: dijkstra(graph, "Warehouse"))]:
            samples=[]
            for _ in range(repeats):
                start=perf_counter(); fn(); samples.append(perf_counter()-start)
            rows.append({"size":n,"algorithm":name,"seconds":sum(samples)/len(samples),"repeats":repeats})
    return rows
