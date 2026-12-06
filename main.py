"""Graph Algorithm Visualizer - command-line entry point."""
import argparse

from graph import Graph, bfs, dfs, dijkstra
from visualizer import animate


def sample_graph():
    """A small weighted graph used for the demo."""
    g = Graph()
    edges = [
        ("A", "B", 4), ("A", "C", 2), ("B", "C", 1),
        ("B", "D", 5), ("C", "D", 8), ("C", "E", 10),
        ("D", "E", 2), ("D", "F", 6), ("E", "F", 3),
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)
    return g


def main():
    parser = argparse.ArgumentParser(description="Graph algorithm visualizer")
    parser.add_argument("algorithm", choices=["bfs", "dfs", "dijkstra"])
    parser.add_argument("--start", default="A", help="start node (default: A)")
    parser.add_argument("--end", default="F", help="end node for dijkstra (default: F)")
    parser.add_argument("--save", metavar="FILE.gif", help="save animation as a GIF")
    args = parser.parse_args()

    graph = sample_graph()
    start, end = args.start.upper(), args.end.upper()
    for name in (start, end) if args.algorithm == "dijkstra" else (start,):
        if name not in graph.adj:
            parser.error(f"node '{name}' not found. Choose from: {', '.join(graph.nodes)}")

    if args.algorithm == "bfs":
        order, steps = bfs(graph, start)
        print("BFS order:", " -> ".join(order))
        animate(graph, steps, f"BFS from {start}",
                final_message="Traversal complete", save=args.save)

    elif args.algorithm == "dfs":
        order, steps = dfs(graph, start)
        print("DFS order:", " -> ".join(order))
        animate(graph, steps, f"DFS from {start}",
                final_message="Traversal complete", save=args.save)

    else:
        dist, path, steps = dijkstra(graph, start, end)
        if path:
            route = " -> ".join(path)
            print(f"Shortest path {start} to {end}: {route} (cost {dist[end]})")
            message = f"Shortest path: {route}  (cost {dist[end]})"
        else:
            print(f"No path from {start} to {end}.")
            message = "No path found"
        animate(graph, steps, f"Dijkstra from {start} to {end}",
                path=path, final_message=message, save=args.save)


if __name__ == "__main__":
    main()
