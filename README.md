# Mini-Courier Planner

An individual B.Tech CSE capstone dashboard for parcel prioritization, vehicle packing, shortest paths, and delivery tour planning. Course: Design & Analysis of Algorithms (ETCCDA302), K.R. Mangalam University.

## Features

- Interactive parcel create, edit, delete, CSV import, sample generation, and export.
- Handwritten stable Merge Sort with runtime observation and selectable deadline, priority, or weight key.
- Exact 0/1 knapsack dynamic programming for priority constrained by vehicle weight; selected and excluded parcels, utilization, and readable DP table for small inputs.
- Handwritten Dijkstra shortest paths on an editable undirected road graph, including unreachable-location reporting.
- Handwritten Nearest Neighbor TSP approximation using shortest-path distances, with return-to-warehouse tour and a highlighted NetworkX graph.
- Runtime comparison data and charts at 10, 50, 100, 500, and 1,000 parcel counts.
- Academic project report and 35 viva questions in `reports/`.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit. The initial parcel data and road network are generated deterministically for a usable first launch. You can also import `datasets/small.csv` or edit roads in the route planner.

## CSV formats

Parcels require `parcel_id,customer,weight,priority,deadline,destination`. Parcel IDs must be unique; weight and priority must be non-negative numbers. Weights are stored in kilograms and the knapsack discretizes to 0.01 kg. Road CSV uses `source,destination,distance`; the app's editor treats roads as undirected and requires finite, strictly positive distances. Sample parcel counts are 10, 50, 100, and 1,000.

## Algorithms

| Algorithm | Purpose | Complexity in this implementation |
| --- | --- | --- |
| Merge Sort | Order parcel rows by a chosen key | O(n log n) time, O(n) auxiliary space |
| 0/1 Knapsack DP | Maximize priority under capacity | O(nW) time and space, where W is capacity in 0.01 kg units |
| Dijkstra | Shortest paths in road graph | O(V² + E) time, O(V) auxiliary space |
| Nearest Neighbor | Approximate a round-trip visit order | O(k²) over k selected destinations; no global-optimum guarantee |

All four are implemented directly in `algorithms/`; NetworkX is used only to draw the graph.

## Project layout

```text
app.py
algorithms/       Manual Merge Sort, knapsack, Dijkstra, and TSP heuristic
utils/            Sample data, timing, and graph plotting helpers
datasets/         Parcel examples and road-edge CSV
tests/            Algorithm correctness and edge-case checks
reports/           Project report and viva preparation
screenshots/       Instructions for collecting real screenshots
```

## Performance and evidence

Use **Performance Analysis → Measure runtimes** to create fresh local timing data and charts. Knapsack measurements use a fixed 30 kg capacity. The timing depends on machine, Python version, and load. Dijkstra uses the same fixed sample graph at each parcel size; its row is included for comparison but is not a graph-size scaling experiment. See the report for interpretation and limitations. No application screenshots are checked in; capture them from the actual running dashboard for submission.

## Run correctness checks

```bash
python -m unittest discover -s tests -v
```

The tests cover empty inputs, zero capacity, over-capacity parcels, duplicate sort keys, invalid and negative values, disconnected graphs, and duplicate or unreachable destinations.

## Academic materials

- [Project report](reports/PROJECT_REPORT.md)
- [Viva preparation (35 Q&A)](reports/VIVA_QUESTIONS.md)
- [Validation status](reports/VALIDATION_STATUS.md)

Before submission, fill the student name, roll number, and semester placeholders in the report and capture genuine screenshots of your own run.
