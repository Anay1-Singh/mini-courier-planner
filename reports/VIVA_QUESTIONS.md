# Mini-Courier Planner Viva Preparation

1. **What problem does this project solve?** It selects important parcels within a vehicle capacity and plans an approximate route for their delivery locations.
2. **Why did you use Merge Sort?** It gives O(n log n) time for all cases and keeps equal-key parcel rows in their original order.
3. **What is Merge Sort's recurrence?** T(n) = 2T(n/2) + Θ(n), which solves to Θ(n log n).
4. **What does stable sorting mean?** Records with equal keys retain their original relative order.
5. **What is Merge Sort's extra space?** O(n) for merged output and recursion overhead.
6. **Which sorting criteria can a user choose?** Deadline, descending priority, or ascending weight.
7. **What is dynamic programming?** It stores solutions to overlapping subproblems and reuses them to build larger solutions.
8. **Why is this a 0/1 Knapsack problem?** Each parcel is either selected once or not selected.
9. **What are the knapsack value and cost here?** Priority is value and parcel weight is cost.
10. **What does the DP table represent?** The best achievable priority for each prefix of parcels and each capacity.
11. **What is knapsack runtime?** O(nW), where W is the capacity represented in integer weight units.
12. **Why call that pseudo-polynomial?** Runtime depends on the numeric capacity W, which can be much larger than its encoded input length.
13. **How is fractional weight handled?** The app converts kilograms to integer hundredths, so 1.25 kg becomes 125 units.
14. **What happens with zero capacity?** No positive-weight parcel is selected; utilization is reported as zero.
15. **What if a parcel exceeds capacity?** It remains unselected and cannot cause vehicle capacity to be exceeded.
16. **What does Dijkstra's algorithm compute?** Shortest distances and predecessor links from one source to every reachable vertex.
17. **Why must Dijkstra's edges be non-negative?** A negative edge could improve a vertex after it was finalized, invalidating its greedy choice.
18. **How is a road graph represented?** As an adjacency map from a location to neighboring locations and distances.
19. **Are roads directed?** The current UI models an undirected road by storing both directions.
20. **What is Dijkstra's complexity here?** O(V² + E) time because it scans for the closest unsettled vertex; auxiliary path state is O(V).
21. **How does the app handle disconnected locations?** They retain infinite distance and are presented as unreachable.
22. **What is a predecessor map used for?** It reconstructs the sequence of road vertices along a shortest path.
23. **What does the Nearest Neighbor heuristic do?** It repeatedly visits the nearest unvisited selected destination and returns to the warehouse.
24. **Why is the route only approximate?** A locally nearest stop can make the remaining tour longer; the greedy method does not compare every possible ordering.
25. **What is its runtime?** O(k²) for k stops in this straightforward repeated scan.
26. **Why use shortest-path distance between delivery stops?** Direct roads may not exist; the shortest road path gives the travel cost between any reachable pair.
27. **How are duplicate parcel destinations handled?** The route uses distinct destinations so the courier does not make redundant stops.
28. **How are multiple parcels at one destination packed?** They are independent knapsack items, while the selected route visits their shared destination once.
29. **How is runtime measured?** With `time.perf_counter()` around calls to the algorithm and averaged over repeated runs.
30. **Why can runtime results differ on another computer?** CPU, operating system, Python version, background load, and input details affect timing.
31. **Does the Dijkstra performance experiment scale graph size?** No. It keeps one sample graph fixed while parcel count varies, so graph scaling needs a separate experiment.
32. **Why use Streamlit?** It provides a Python-first way to build an interactive dashboard suitable for a classroom demonstration.
33. **Why use Pandas?** It helps validate, edit, display, and export tabular parcel and road data.
34. **What does NetworkX do in this project?** It lays out and draws the road graph; the required shortest-path algorithm is implemented manually.
35. **What limitations would you address next?** Real map distances, multiple vehicles, time windows, traffic, and route improvement such as 2-opt.
