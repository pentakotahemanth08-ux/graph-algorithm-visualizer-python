"""Graph data structure with BFS, DFS and Dijkstra.

Every algorithm records its progress as a list of "steps" so that the
visualizer can replay it frame by frame.
"""
import heapq
from collections import deque


class Graph:
    """An undirected, weighted graph stored as an adjacency list."""

    def __init__(self):
        self.adj = {}  # node -> list of (neighbor, weight)

    def add_node(self, node):
        self.adj.setdefault(node, [])

    def add_edge(self, u, v, weight=1):
        if weight < 0:
            raise ValueError("Negative weights are not supported")
        self.add_node(u)
        self.add_node(v)
        self.adj[u].append((v, weight))
        self.adj[v].append((u, weight))

    @property
    def nodes(self):
        return sorted(self.adj)

    def edges(self):
        """Return each undirected edge once as (u, v, weight)."""
        seen = set()
        result = []
        for u in self.adj:
            for v, w in self.adj[u]:
                key = frozenset((u, v))
                if key not in seen:
                    seen.add(key)
                    result.append((u, v, w))
        return result


def bfs(graph, start):
    """Breadth-first search. Returns (visit_order, steps)."""
    order, steps, tree_edges = [], [], []
    seen = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor, _ in sorted(graph.adj[node]):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
                tree_edges.append((node, neighbor))
        steps.append({
            "current": node,
            "visited": list(order),
            "frontier": list(queue),
            "tree_edges": list(tree_edges),
            "message": f"Visit {node}  |  queue: {list(queue)}",
        })
    return order, steps


def dfs(graph, start):
    """Depth-first search (iterative). Returns (visit_order, steps)."""
    order, steps, tree_edges = [], [], []
    visited = set()
    stack = [(start, None)]

    while stack:
        node, parent = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        if parent is not None:
            tree_edges.append((parent, node))
        for neighbor, _ in sorted(graph.adj[node], reverse=True):
            if neighbor not in visited:
                stack.append((neighbor, node))
        waiting = [n for n, _ in reversed(stack) if n not in visited]
        steps.append({
            "current": node,
            "visited": list(order),
            "frontier": list(dict.fromkeys(waiting)),
            "tree_edges": list(tree_edges),
            "message": f"Visit {node}  |  stack top: {waiting[0] if waiting else '-'}",
        })
    return order, steps


def dijkstra(graph, start, end=None):
    """Dijkstra's shortest paths. Returns (distances, path_to_end, steps)."""
    inf = float("inf")
    dist = {n: inf for n in graph.adj}
    dist[start] = 0
    prev = {}
    heap = [(0, start)]
    done, order, steps, tree_edges = set(), [], [], []

    while heap:
        d, node = heapq.heappop(heap)
        if node in done:
            continue
        done.add(node)
        order.append(node)
        if node in prev:
            tree_edges.append((prev[node], node))
        for neighbor, weight in graph.adj[node]:
            if neighbor not in done and d + weight < dist[neighbor]:
                dist[neighbor] = d + weight
                prev[neighbor] = node
                heapq.heappush(heap, (dist[neighbor], neighbor))
        steps.append({
            "current": node,
            "visited": list(order),
            "frontier": [n for n in dist if dist[n] < inf and n not in done],
            "tree_edges": list(tree_edges),
            "dist": dict(dist),
            "message": f"Finalize {node} (distance {d})",
        })
        if end is not None and node == end:
            break

    path = []
    if end is not None and dist[end] < inf:
        node = end
        while node != start:
            path.append(node)
            node = prev[node]
        path.append(start)
        path.reverse()
    return dist, path, steps
