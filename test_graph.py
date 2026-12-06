import unittest

from graph import Graph, bfs, dfs, dijkstra


def build():
    g = Graph()
    for u, v, w in [("A", "B", 4), ("A", "C", 2), ("B", "C", 1),
                    ("B", "D", 5), ("C", "D", 8), ("C", "E", 10),
                    ("D", "E", 2), ("D", "F", 6), ("E", "F", 3)]:
        g.add_edge(u, v, w)
    return g


class GraphTests(unittest.TestCase):
    def test_bfs_visits_every_node_once(self):
        order, _ = bfs(build(), "A")
        self.assertEqual(sorted(order), ["A", "B", "C", "D", "E", "F"])
        self.assertEqual(order[0], "A")

    def test_bfs_order(self):
        order, _ = bfs(build(), "A")
        self.assertEqual(order, ["A", "B", "C", "D", "E", "F"])

    def test_dfs_visits_every_node_once(self):
        order, _ = dfs(build(), "A")
        self.assertEqual(sorted(order), ["A", "B", "C", "D", "E", "F"])

    def test_dijkstra_distance_and_path(self):
        dist, path, _ = dijkstra(build(), "A", "F")
        self.assertEqual(dist["F"], 13)
        self.assertEqual(path, ["A", "C", "B", "D", "E", "F"])

    def test_dijkstra_unreachable(self):
        g = build()
        g.add_node("Z")
        _, path, _ = dijkstra(g, "A", "Z")
        self.assertEqual(path, [])

    def test_negative_weight_rejected(self):
        with self.assertRaises(ValueError):
            Graph().add_edge("A", "B", -1)


if __name__ == "__main__":
    unittest.main()
