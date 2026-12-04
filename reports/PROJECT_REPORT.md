# Mini-Courier Planner – Intelligent Parcel and Delivery Route Optimization System

## Cover page

**A B.Tech CSE capstone project report**  
**Course:** Design & Analysis of Algorithms (ETCCDA302)  
**Institution:** K.R. Mangalam University  
**Student name:** ____________________  
**Roll number:** ____________________  
**Semester:** ____________________  
**Academic year:** ____________________

## Abstract

Mini-Courier Planner combines parcel selection and road route planning in an interactive Python dashboard. It orders parcel records with a manually implemented Merge Sort, chooses a high-priority set that fits a vehicle using 0/1 Knapsack dynamic programming, computes road shortest paths with Dijkstra's algorithm, and builds a delivery circuit with the Nearest Neighbor TSP heuristic. Users can edit data, upload CSV files, adjust the road graph, inspect algorithm outputs, and measure local runtimes. The system is intended as an understandable algorithm demonstration, not a production fleet optimizer.

## 1. Introduction and problem statement

A courier vehicle has limited carrying capacity, while parcels differ in weight and urgency. The delivery locations are connected by roads with different distances. The planning problem is to choose valuable parcels that fit, then visit their destinations efficiently and return to the warehouse. Exact global route optimization becomes expensive as stop count grows, so the project uses a clear approximation after computing shortest road distances.

## 2. Objectives

1. Maintain parcels with ID, customer, weight, priority, deadline, and destination.
2. Demonstrate stable comparison-based sorting without calling a library sort algorithm for the core operation.
3. Find an optimal 0/1 parcel subset for the chosen integerized capacity.
4. Find shortest paths over positive weighted road edges and report disconnected nodes.
5. Generate and visualize a warehouse round trip over selected destinations.
6. Measure runtime using `time.perf_counter()` and explain the observed measurements without presenting them as universal benchmarks.

## 3. Requirements and design

**Software:** Python 3, Streamlit, Pandas, Matplotlib, NetworkX, CSV.  
**Inputs:** Parcel CSV or editor rows; non-negative capacity; positive undirected road distances.  
**Outputs:** Sorted parcel list, selected/unselected pack plan, DP table for small inputs, shortest paths, approximate tour, graph, and runtime charts.

### System architecture

The Streamlit UI (`app.py`) owns the session state and validates user edits. `algorithms/` contains the handwritten algorithm implementations. `utils/` generates deterministic sample data, measures runtimes, and draws graphs. `datasets/` contains example CSV files. `tests/` contains standard-library unit tests.

### Workflow

```text
Parcel CSV/editor → validation → Merge Sort view
                         └────→ Knapsack DP → selected destinations ─┐
Road edge editor → weighted graph → Dijkstra all-pairs legs ──────────┤
                                                                     ↓
                                               Nearest Neighbor round trip
                                                                     ↓
                                                     metrics + graph view
```

### Graph representation

The road network is an adjacency map: `graph[u][v] = distance`. Roads are undirected in the UI and stored in both directions. Distances must be positive. A disconnected node retains infinite tentative distance and is reported as unreachable.

## 4. Algorithms

### 4.1 Stable Merge Sort

The input is recursively divided in half; sorted halves are merged by comparing the user-selected key. The left item wins a tie, preserving order for equal keys.

```text
MERGE-SORT(A)
  if length(A) ≤ 1: return A
  divide A into left and right halves
  return MERGE(MERGE-SORT(left), MERGE-SORT(right))
```

Time is Θ(n log n) in all cases; auxiliary space is O(n). It is stable and predictable. It requires extra memory and recursion. Supported criteria are deadline, descending priority, and ascending weight.

### 4.2 0/1 Knapsack by dynamic programming

Each parcel is either included once or excluded. Priority is the value; weight is the cost. Weight and capacity use 0.01 kg integer units.

```text
KNAPSACK(items, capacity W)
  dp[0..n][0..W] = 0
  for i = 1..n:
    for c = 0..W:
      dp[i][c] = dp[i-1][c]
      if weight[i] ≤ c:
        dp[i][c] = max(dp[i][c], priority[i] + dp[i-1][c-weight[i]])
  trace back from dp[n][W] to recover chosen rows
```

Time and memory are O(nW), where W is capacity in hundredths of a kilogram (pseudo-polynomial, not polynomial in the number of bits needed to encode W). The optimum is exact for integer priorities and the discretized weights. Large capacity values can make the table expensive; the interface limits the visible DP table to at most 15 parcels and 1 kg so the complete table remains readable.

### 4.3 Dijkstra shortest paths

The implementation repeatedly selects the unsettled vertex with minimum tentative distance and relaxes its outgoing edges. It uses a simple scan rather than a priority queue.

```text
DIJKSTRA(G, source)
  distance[source] = 0; all other distances = infinity
  while a reachable unsettled vertex exists:
    u = unsettled vertex with smallest distance
    settle u
    for each edge (u,v,w):
      if distance[u] + w < distance[v]: update distance[v], predecessor[v]
```

With the adjacency-map/simple-scan version, time is O(V² + E), and auxiliary distance/predecessor storage is O(V). It requires non-negative edge weights. The predecessor map reconstructs paths.

### 4.4 Nearest Neighbor TSP approximation

Starting at the warehouse, select the closest unvisited destination by shortest-path distance, repeat, then return to the warehouse. Duplicate destinations are collapsed. If no remaining destination is reachable, the route reports it.

```text
route = [warehouse]
while unvisited is not empty:
  next = nearest reachable unvisited destination
  append next; remove next from unvisited
append warehouse if reachable
```

The greedy selection takes O(k²) for k destinations. It is an approximation because the closest next stop is a local decision; it may make later legs longer and does not guarantee the globally shortest tour.

## 5. Implementation details

The dashboard starts with deterministic example data. Parcel rows can be edited in a table, imported from CSV, downloaded, or reset to generated samples. Required parcel columns are `parcel_id,customer,weight,priority,deadline,destination`; IDs must be unique and numeric weights/priorities cannot be negative. The road editor accepts `source,destination,distance` edges. The graph visualization uses NetworkX and Matplotlib; NetworkX does not implement any required algorithm.

## 6. Testing

Run `python -m unittest discover -s tests -v`. The test module checks empty sorting, stable duplicate keys, zero capacity, optimal selection, parcels heavier than capacity, negative inputs, a disconnected graph, shortest path reconstruction, negative-edge rejection, duplicate stops, and unreachable route destinations. In the preparation workspace, tests could not be run because no usable Python interpreter was installed; see `VALIDATION_STATUS.md`. Record the actual run output in the final submission evidence.

## 7. Performance analysis

The dashboard measures Merge Sort, knapsack, and Dijkstra with `perf_counter()` over input sizes 10, 50, 100, 500, and 1,000, and plots the resulting table. Each value is the mean of three runs on the current machine. Knapsack uses a fixed 30 kg capacity and a packed integer DP table; runtime observations are machine-dependent. The current Dijkstra experiment intentionally holds the road graph fixed and therefore does not show scaling with V or E. Capture a fresh runtime CSV/chart from the target machine before reporting numerical conclusions.

**Potential optimizations:** use a heap for Dijkstra (O((V+E) log V)), rolling DP rows when the full table is not needed (O(W) memory), integer scaling chosen from input precision, stronger routing heuristics or local search, and profiling on representative road graphs.

## 8. Results and limitations

The application integrates all four required algorithms and supports a route over only the destinations of parcels selected by knapsack. Shortest-path distances are used as pairwise route costs. The application does not model traffic, time windows, multiple vehicles, service times, or asymmetric roads. The nearest-neighbor tour is not globally optimal. The knapsack capacity is discretized at 0.01 kg. The graph drawing is a schematic layout, not a geographic map.

## 9. Demonstration evidence

Screenshots are intentionally not fabricated. Capture the following from a live run and save them under `screenshots/`: (1) dashboard metrics and graph, (2) packing result and DP table, (3) route sequence and highlighted roads, and (4) performance table/charts after measurement. Include the generated `runtime_measurements.csv` and note Python version and machine for reproducibility.

## 10. Future scope

Add multiple vehicle capacities, delivery time windows, open data for real road maps, route improvement with 2-opt, asynchronous performance experiments, and exportable PDF reporting. Validate larger road graphs and support one-way roads if the problem statement requires directed networks.

## 11. Conclusion

Mini-Courier Planner makes sorting, capacity optimization, shortest paths, and approximate routing concrete in a student-friendly dashboard. Modular code and visible intermediate results support study and demonstration. Its simplifications are documented so that measured outcomes are interpreted in context.

## References

1. T. H. Cormen, C. E. Leiserson, R. L. Rivest, and C. Stein, *Introduction to Algorithms*, 4th ed., MIT Press, 2022.
2. E. W. Dijkstra, “A note on two problems in connexion with graphs,” *Numerische Mathematik*, vol. 1, pp. 269–271, 1959.
3. G. B. Dantzig, “Discrete-variable extremum problems,” *Operations Research*, vol. 5, no. 2, pp. 266–288, 1957.
4. Python Software Foundation, Python 3 documentation, https://docs.python.org/3/.
5. Streamlit documentation, https://docs.streamlit.io/.
