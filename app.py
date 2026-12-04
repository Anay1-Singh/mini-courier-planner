"""Mini-Courier Planner: parcel packing and road route optimization demo."""
from __future__ import annotations
import time
import math
import pandas as pd
import streamlit as st
from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack_01
from algorithms.dijkstra import dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbor_tour
from utils.dataset_generator import sample_parcels, sample_graph
from utils.performance import measure_performance
from utils.visualization import graph_figure

st.set_page_config(page_title="Mini Courier Planner", page_icon="📦", layout="wide")
st.markdown("""<style>
.stApp{background:#f4f7fb;color:#14213d} section[data-testid="stSidebar"]{background:#10233f}
section[data-testid="stSidebar"] *{color:#f8fafc!important}.block-container{padding-top:1.5rem;max-width:1440px}
div[data-testid="stMetric"]{background:white;border:1px solid #dce5f0;padding:18px;border-radius:12px;box-shadow:0 2px 8px #10233f0d}
h1,h2,h3{color:#10233f}
</style>""", unsafe_allow_html=True)

REQUIRED={"parcel_id","customer","weight","priority","deadline","destination"}
if "parcels" not in st.session_state: st.session_state.parcels=sample_parcels(18)
if "graph" not in st.session_state: st.session_state.graph=sample_graph()
if "capacity" not in st.session_state: st.session_state.capacity=30.0
if "route_result" not in st.session_state: st.session_state.route_result=None

def validate_parcels(frame: pd.DataFrame) -> pd.DataFrame:
    missing=REQUIRED-set(frame.columns)
    if missing: raise ValueError("Missing CSV columns: "+", ".join(sorted(missing)))
    frame=frame[list(REQUIRED)].copy()
    frame["weight"]=pd.to_numeric(frame.weight,errors="raise")
    frame["priority"]=pd.to_numeric(frame.priority,errors="raise")
    if frame[["weight","priority"]].isna().any().any(): raise ValueError("Weight and priority are required numbers.")
    if (frame.weight<0).any() or (frame.priority<0).any(): raise ValueError("Weight and priority must be non-negative.")
    if frame.parcel_id.astype(str).duplicated().any(): raise ValueError("Parcel IDs must be unique.")
    if frame[["deadline","destination","customer"]].isna().any().any() or frame.destination.astype(str).str.strip().eq("").any(): raise ValueError("Customer, deadline, and destination are required.")
    for col in ("parcel_id","customer","deadline","destination"): frame[col]=frame[col].astype(str)
    return frame

st.sidebar.title("📦 Mini Courier")
st.sidebar.caption("Intelligent parcel & route planning")
page=st.sidebar.radio("Workspace",["Dashboard","Parcel Management","Packing Optimization","Delivery Route Planner","Performance Analysis","Algorithm Guide","Project & Viva"])
st.sidebar.divider(); st.sidebar.write("**Vehicle capacity**")
st.session_state.capacity=st.sidebar.number_input("Maximum weight (kg)",min_value=0.0,value=float(st.session_state.capacity),step=1.0)
parcels=st.session_state.parcels
packing=knapsack_01(parcels,int(st.session_state.capacity*100)/100)

def make_route():
    destinations=list(dict.fromkeys(p["destination"] for p in packing["selected"]))
    distance_maps={}; previous_maps={}
    for node in st.session_state.graph:
        distance_maps[node],previous_maps[node]=dijkstra(st.session_state.graph,node)
    result=nearest_neighbor_tour("Warehouse",destinations,distance_maps)
    expanded=[]
    for a,b in zip(result["route"],result["route"][1:]):
        leg=reconstruct_path(previous_maps.get(a,{}),a,b)
        if leg: expanded.extend(leg if not expanded else leg[1:])
    result["road_route"]=expanded or result["route"]
    return result

def header(title, sub): st.title(title); st.caption(sub)

if page=="Dashboard":
    header("Delivery operations dashboard","Optimize what goes in the vehicle, then plan a compact delivery circuit.")
    if st.button("Generate delivery route",type="primary"): st.session_state.route_result=make_route()
    r=st.session_state.route_result
    metrics=st.columns(6)
    vals=[("Total parcels",len(parcels)),("Selected",len(packing["selected"])),("Vehicle capacity",f"{st.session_state.capacity:g} kg"),("Utilization",f"{packing['utilization']:.1f}%"),("Route distance",f"{r['distance']:.1f} km" if r else "—"),("Priority score",packing["total_priority"])]
    for col,(label,value) in zip(metrics,vals): col.metric(label,value)
    left,right=st.columns([1.15,1])
    with left:
        st.subheader("Current packing plan")
        st.progress(min(1.0,packing["utilization"]/100),text=f"{packing['total_weight']:.2f} kg loaded · {packing['remaining_capacity']:.2f} kg remaining")
        st.dataframe(pd.DataFrame(packing["selected"]),use_container_width=True,hide_index=True)
    with right:
        st.subheader("Road network")
        st.pyplot(graph_figure(st.session_state.graph,r["road_route"] if r else None),use_container_width=True)
    if r: st.info("Route: "+" → ".join(r["route"])+(f" · unreachable: {', '.join(r['unreachable'])}" if r["unreachable"] else ""))

elif page=="Parcel Management":
    header("Parcel management","Edit the working parcel list or import a CSV with the six required columns.")
    upload=st.file_uploader("Upload parcel CSV",type=["csv"])
    c1,c2=st.columns(2)
    with c1:
        sample_size=st.selectbox("Sample size",[10,50,100,1000],index=0)
        if st.button("Load sample dataset"): st.session_state.parcels=sample_parcels(sample_size); st.rerun()
    with c2: st.download_button("Download current CSV",pd.DataFrame(parcels).to_csv(index=False).encode(),"parcels.csv","text/csv")
    if upload:
        try: st.session_state.parcels=validate_parcels(pd.read_csv(upload)).to_dict("records"); st.success("Dataset loaded."); st.rerun()
        except Exception as exc: st.error(f"Could not load CSV: {exc}")
    edited=st.data_editor(pd.DataFrame(parcels),num_rows="dynamic",use_container_width=True,key="parcel_editor",column_config={"weight":st.column_config.NumberColumn(min_value=0,format="%.2f"),"priority":st.column_config.NumberColumn(min_value=0,step=1)})
    if st.button("Save parcel changes",type="primary"):
        try: st.session_state.parcels=validate_parcels(edited).to_dict("records"); st.success("Changes saved."); st.rerun()
        except Exception as exc: st.error(f"Please correct the parcel data: {exc}")

elif page=="Packing Optimization":
    header("Packing optimization","Stable merge sort prioritizes the list; 0/1 knapsack selects the highest value that fits.")
    criterion=st.selectbox("Sort parcels by",["Deadline","Priority (highest first)","Weight (lightest first)"])
    started=time.perf_counter()
    key={"Deadline":lambda p:p["deadline"],"Priority (highest first)":lambda p:p["priority"],"Weight (lightest first)":lambda p:p["weight"]}[criterion]
    sorted_rows=merge_sort(parcels,key=key,reverse=criterion=="Priority (highest first)")
    sort_time=time.perf_counter()-started
    st.caption(f"Manual Merge Sort runtime: {sort_time*1000:.4f} ms · O(n log n) time · O(n) auxiliary space")
    st.subheader("Sorted parcel order"); st.dataframe(pd.DataFrame(sorted_rows),use_container_width=True,hide_index=True)
    st.subheader("Knapsack result")
    a,b,c=st.columns(3); a.metric("Total weight",f"{packing['total_weight']:.2f} kg"); b.metric("Priority score",packing["total_priority"]); c.metric("Utilization",f"{packing['utilization']:.1f}%")
    st.progress(min(1.0,packing["utilization"]/100),text=f"{packing['remaining_capacity']:.2f} kg capacity remaining")
    tabs=st.tabs([f"Selected ({len(packing['selected'])})",f"Not selected ({len(packing['unselected'])})","DP table"])
    with tabs[0]: st.dataframe(pd.DataFrame(packing["selected"]),use_container_width=True,hide_index=True)
    with tabs[1]: st.dataframe(pd.DataFrame(packing["unselected"]),use_container_width=True,hide_index=True)
    with tabs[2]:
        if packing["dp_table"] is None: st.info("DP table is shown for at most 15 parcels and 1 kg capacity (100 weight units) to keep the full table readable.")
        else: st.dataframe(pd.DataFrame(packing["dp_table"],columns=[f"{i/100:g}" for i in range(len(packing["dp_table"][0]))],index=["0"]+[p["parcel_id"] for p in parcels]),use_container_width=True)

elif page=="Delivery Route Planner":
    header("Delivery route planner","Edit the undirected road list, calculate shortest paths, and approximate a round trip.")
    edges=[{"source":u,"destination":v,"distance":w} for u,e in st.session_state.graph.items() for v,w in e.items() if u<v]
    edited=st.data_editor(pd.DataFrame(edges),num_rows="dynamic",use_container_width=True,key="edge_editor",column_config={"distance":st.column_config.NumberColumn(min_value=0.01,format="%.2f")})
    if st.button("Save road network"):
        try:
            g={"Warehouse":{}}
            for row in edited.to_dict("records"):
                a,b=str(row["source"]).strip(),str(row["destination"]).strip(); w=float(row["distance"])
                if not a or not b or not math.isfinite(w) or w<=0: raise ValueError("Road endpoints are required and distance must be a finite positive number.")
                g.setdefault(a,{})[b]=w; g.setdefault(b,{})[a]=w
            st.session_state.graph=g; st.success("Road network saved."); st.rerun()
        except Exception as exc: st.error(f"Invalid road network: {exc}")
    if st.button("Plan route for selected parcels",type="primary"): st.session_state.route_result=make_route(); st.rerun()
    result=st.session_state.route_result
    if result:
        st.metric("Round-trip distance",f"{result['distance']:.2f} km")
        st.write("**Delivery order:** "+" → ".join(result["route"]))
        if result["unreachable"]: st.warning("Unreachable location(s): "+", ".join(result["unreachable"]))
        st.pyplot(graph_figure(st.session_state.graph,result["road_route"]),use_container_width=True)
    st.subheader("Shortest paths from warehouse")
    distances,previous=dijkstra(st.session_state.graph,"Warehouse"); records=[]
    for node,distance in sorted(distances.items()):
        if node=="Warehouse": continue
        path=reconstruct_path(previous,"Warehouse",node)
        records.append({"destination":node,"distance (km)":distance if distance<float("inf") else "Unreachable","path":" → ".join(path) if path else "Unreachable"})
    st.dataframe(pd.DataFrame(records),use_container_width=True,hide_index=True)
    st.caption("Nearest Neighbor is an approximation: each step chooses the nearest remaining stop. A locally best choice can block a globally shortest tour.")

elif page=="Performance Analysis":
    header("Performance analysis","Measured on this runtime with perf_counter; timing depends on hardware and Python version.")
    st.caption("Knapsack is pseudo-polynomial in capacity. Dijkstra timings use the fixed sample road graph; parcel count changes only the displayed input size.")
    if st.button("Measure runtimes",type="primary"):
        with st.spinner("Measuring algorithms…"): st.session_state.perf=pd.DataFrame(measure_performance())
    if "perf" in st.session_state:
        data=st.session_state.perf; st.dataframe(data,use_container_width=True,hide_index=True)
        st.line_chart(data.pivot(index="size",columns="algorithm",values="seconds")); st.bar_chart(data.pivot(index="size",columns="algorithm",values="seconds"))
        st.download_button("Download measurements",data.to_csv(index=False).encode(),"runtime_measurements.csv","text/csv")
    else: st.info("Run the measurement to create actual timing observations; no values are prefilled.")

elif page=="Algorithm Guide":
    header("Algorithm guide","Core algorithm ideas, pseudocode, complexity, and limitations.")
    with st.expander("Merge Sort · parcel ordering",expanded=True):
        st.write("Split the list in half, recursively sort both halves, then merge them in order. Stable ordering preserves input order for equal keys.")
        st.code("merge_sort(A):\n  if |A| ≤ 1: return A\n  split A into L, R\n  return merge(merge_sort(L), merge_sort(R))")
        st.write("Time: O(n log n) best/average/worst. Extra space: O(n). Stable and predictable, but uses additional memory.")
    with st.expander("0/1 Knapsack · vehicle packing"):
        st.write("For each parcel and each capacity, compare skipping it with taking it once. The table stores the best priority achievable so far.")
        st.code("for each parcel i:\n  for capacity c from 0 to W:\n    best[i,c] = best[i-1,c]\n    if weight[i] ≤ c:\n      best[i,c] = max(best[i,c], priority[i] + best[i-1,c-weight[i])")
        st.write("Time and space: O(nW), where W is capacity in hundredths of a weight unit. Exact optimum, but pseudo-polynomial and large capacities consume memory.")
    with st.expander("Dijkstra · road shortest paths"):
        st.write("Repeatedly settle the not-yet-settled location with the smallest known distance and relax its outgoing roads.")
        st.code("dist[source] = 0\nwhile an unsettled reachable vertex exists:\n  u = vertex with smallest dist[u]\n  settle u\n  for each edge (u,v,w): relax dist[v] using dist[u] + w")
        st.write("This adjacency-map implementation is O(V² + E), O(V) auxiliary space. Road distances must be non-negative; disconnected places stay unreachable.")
    with st.expander("Nearest Neighbor TSP · delivery order"):
        st.write("Starting at the warehouse, repeatedly visit the closest unvisited selected destination using shortest-path distances, then return to the warehouse.")
        st.write("O(k²) for k stops. It is a heuristic: fast and understandable, but it does not guarantee the globally optimal tour.")
    st.subheader("Workflow"); st.graphviz_chart('digraph { rankdir=LR; Parcels -> Sort; Parcels -> Knapsack; Knapsack -> Destinations; Roads -> Dijkstra; Destinations -> Dijkstra; Dijkstra -> NearestNeighbor; NearestNeighbor -> Route }')

else:
    header("Project submission notes","Academic report and viva preparation materials are included in the repository.")
    st.markdown("""- **Course:** Design & Analysis of Algorithms (ETCCDA302), K.R. Mangalam University
- **Run:** `pip install -r requirements.txt` then `streamlit run app.py`
- **Report:** `reports/PROJECT_REPORT.md`
- **Viva:** `reports/VIVA_QUESTIONS.md`
- **Screenshots:** See `screenshots/README.md`; capture them from a real running app session.

Fill in the student name, roll number, and semester on the report cover. The example CSV graph is undirected and uses positive distances.""")
