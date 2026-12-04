import unittest
from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack_01
from algorithms.dijkstra import dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbor_tour

class AlgorithmTests(unittest.TestCase):
    def test_merge_sort_empty_duplicates_and_stability(self):
        self.assertEqual(merge_sort([],key=lambda x:x),[])
        rows=[("a",2),("b",1),("c",1)]
        self.assertEqual(merge_sort(rows,key=lambda x:x[1]),[("b",1),("c",1),("a",2)])
    def test_knapsack_zero_capacity_and_optimum(self):
        rows=[{"parcel_id":"a","weight":2,"priority":3},{"parcel_id":"b","weight":3,"priority":4},{"parcel_id":"c","weight":4,"priority":5}]
        self.assertEqual(knapsack_01(rows,0)["selected"],[])
        result=knapsack_01(rows,5)
        self.assertEqual({p["parcel_id"] for p in result["selected"]},{"a","b"})
        self.assertAlmostEqual(result["total_weight"],5)
    def test_knapsack_too_heavy_and_invalid(self):
        self.assertEqual(knapsack_01([{"weight":4,"priority":8}],2)["selected"],[])
        with self.assertRaises(ValueError): knapsack_01([], -1)
        with self.assertRaises(ValueError): knapsack_01([{"weight":-1,"priority":2}],3)
        with self.assertRaises(ValueError): knapsack_01([{"weight":1,"priority":-2}],3)
    def test_dijkstra_paths_and_disconnected(self):
        graph={"A":{"B":2},"B":{"A":2},"C":{}}
        distances,previous=dijkstra(graph,"A")
        self.assertEqual(distances["B"],2)
        self.assertEqual(reconstruct_path(previous,"A","B"),["A","B"])
        self.assertEqual(reconstruct_path(previous,"A","C"),[])
    def test_dijkstra_rejects_negative_edge(self):
        with self.assertRaises(ValueError): dijkstra({"A":{"B":-1}},"A")
    def test_tour_deduplicates_stops_and_handles_unreachable(self):
        distances={"W":{"A":2,"B":5},"A":{"W":2,"B":1},"B":{"A":1,"W":5}}
        self.assertEqual(nearest_neighbor_tour("W",["A","A","B"],distances)["route"],["W","A","B","W"])
        result=nearest_neighbor_tour("W",["C"],distances)
        self.assertEqual(result["unreachable"],["C"])

if __name__=="__main__": unittest.main()
