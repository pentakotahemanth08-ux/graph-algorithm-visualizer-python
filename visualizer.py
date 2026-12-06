"""Matplotlib visualizer that replays algorithm steps as an animation."""
import math

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Patch

NODE_COLORS = {
    "unvisited": "#d0d7de",
    "frontier": "#79c0ff",
    "visited": "#56d364",
    "current": "#f2cc60",
    "path": "#ff7b72",
}


def circular_layout(nodes):
    """Place nodes evenly on a circle."""
    n = len(nodes)
    return {
        node: (math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n))
        for i, node in enumerate(nodes)
    }


def _node_color(node, step, path_nodes):
    if node in path_nodes:
        return NODE_COLORS["path"]
    if node == step["current"]:
        return NODE_COLORS["current"]
    if node in step["visited"]:
        return NODE_COLORS["visited"]
    if node in step["frontier"]:
        return NODE_COLORS["frontier"]
    return NODE_COLORS["unvisited"]


def draw_frame(ax, graph, pos, step, title, path):
    """Draw one step of the algorithm."""
    ax.clear()
    ax.set_title(f"{title}\n{step['message']}", fontsize=13)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.45)

    final = step.get("final", False)
    tree = {frozenset(e) for e in step.get("tree_edges", [])}
    path_edges = {frozenset(e) for e in zip(path, path[1:])} if final else set()
    path_nodes = set(path) if final else set()

    # Edges and weights
    for u, v, w in graph.edges():
        (x1, y1), (x2, y2) = pos[u], pos[v]
        key = frozenset((u, v))
        if key in path_edges:
            color, width = NODE_COLORS["path"], 5
        elif key in tree:
            color, width = "#2da44e", 3.5
        else:
            color, width = "#afb8c1", 1.5
        ax.plot([x1, x2], [y1, y2], color=color, linewidth=width, zorder=1)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), fontsize=10,
                ha="center", va="center", zorder=2,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))

    # Nodes
    for node in graph.nodes:
        x, y = pos[node]
        ax.scatter([x], [y], s=1400, color=_node_color(node, step, path_nodes),
                   edgecolors="#24292f", linewidths=2, zorder=3)
        ax.text(x, y, node, ha="center", va="center", fontsize=14,
                fontweight="bold", zorder=4)
        if "dist" in step:
            d = step["dist"][node]
            label = "\u221e" if d == float("inf") else str(d)
            ax.annotate(label, (x, y), xytext=(0, -34), textcoords="offset points",
                        ha="center", fontsize=10, color="#0550ae")

    legend = [Patch(color=NODE_COLORS[k], label=k.capitalize())
              for k in ("unvisited", "frontier", "current", "visited")]
    if path:
        legend.append(Patch(color=NODE_COLORS["path"], label="Path"))
    ax.legend(handles=legend, loc="lower center", ncol=len(legend),
              fontsize=9, frameon=False, bbox_to_anchor=(0.5, -0.04))


def animate(graph, steps, title, path=None, final_message="Done",
            save=None, interval=1200):
    """Play the steps as an animation, or save them as a GIF."""
    path = path or []
    pos = circular_layout(graph.nodes)
    last = dict(steps[-1], message=final_message, final=True)
    frames = steps + [last]

    fig, ax = plt.subplots(figsize=(7, 7))

    def update(i):
        draw_frame(ax, graph, pos, frames[i], title, path)

    ani = FuncAnimation(fig, update, frames=len(frames),
                        interval=interval, repeat=False)
    if save:
        ani.save(save, writer=PillowWriter(fps=1))
        print(f"Saved animation to {save}")
        plt.close(fig)
    else:
        plt.show()
    return ani
