<div align="center">

![header](https://capsule-render.vercel.app/api?type=waving&color=0:3776AB,100:FFD43B&height=200&section=header&text=Graph%20Algorithm%20Visualizer&fontSize=38&fontColor=ffffff&animation=fadeIn&desc=Watch%20BFS%2C%20DFS%20and%20Dijkstra%20think%2C%20step%20by%20step&descSize=16&descAlignY=72)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=plotly&logoColor=white)
![Graph Theory](https://img.shields.io/badge/Topic-Graph%20Theory-8A2BE2?style=for-the-badge)
![Tests](https://img.shields.io/badge/Unit%20Tests-6%20passing-brightgreen?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

**Algorithms are easier to understand when you can see them move.**

</div>

---

## 📖 About
This project animates three classic graph algorithms on a weighted graph. Every step is drawn: the node being processed, the nodes waiting in the queue or stack, the nodes already finished, and the tree built along the way. Animations can be exported as GIFs.

## 🎬 Demo

<div align="center">

| BFS | DFS | Dijkstra |
|:---:|:---:|:---:|
| <img src="assets/bfs-demo.gif" width="260"> | <img src="assets/dfs-demo.gif" width="260"> | <img src="assets/dijkstra-demo.gif" width="260"> |

</div>

## ✨ Features

| | Feature | What it does |
|---|---|---|
| 🌊 | **BFS** | Level-by-level traversal using a queue |
| 🕳️ | **DFS** | Deep traversal using a stack |
| 🛣️ | **Dijkstra** | Shortest path with a priority queue, with live distances on each node |
| 🎨 | **Colour-coded steps** | Grey = unvisited, blue = waiting, yellow = current, green = done, red = final path |
| 🎞️ | **GIF export** | Save any run with `--save` |
| ✅ | **Unit tests** | Algorithms are tested with `unittest` |

## 🧠 How the algorithms work

| Algorithm | Data structure | Finds | Time complexity |
|---|---|---|---|
| BFS | Queue | Fewest-edge paths | O(V + E) |
| DFS | Stack | Deep traversal order | O(V + E) |
| Dijkstra | Min-heap | Lowest-cost paths (non-negative weights) | O((V + E) log V) |

## 🚀 Getting Started

```bash
git clone https://github.com/YOUR-USERNAME/graph-algorithm-visualizer-python.git
cd graph-algorithm-visualizer-python
pip install -r requirements.txt
```

### Run

```bash
python main.py bfs                                   # BFS from A
python main.py dfs --start C                         # DFS from C
python main.py dijkstra --start A --end F            # shortest path A to F
python main.py dijkstra --save assets/my-demo.gif    # save as a GIF
```

Example output:
```text
Shortest path A to F: A -> C -> B -> D -> E -> F (cost 13)
```

### Test
```bash
python -m unittest -v
```

## 📁 Project Structure

```text
graph-algorithm-visualizer-python/
├── graph.py          # Graph class and the three algorithms
├── visualizer.py     # Matplotlib animation and GIF export
├── main.py           # Command-line interface
├── test_graph.py     # Unit tests
├── requirements.txt
├── assets/           # Demo GIFs
└── README.md
```

## 🗺️ Roadmap
- [x] BFS, DFS and Dijkstra with animation
- [x] GIF export
- [x] Unit tests
- [ ] Load your own graph from a file
- [ ] Kruskal's and Prim's minimum spanning tree
- [ ] Interactive node placement

## 🎓 What I Learned
- Modelling a graph as an adjacency list
- Why each algorithm needs a different data structure (queue, stack, heap)
- Recording algorithm state as steps, so that logic and drawing stay separate
- Building a command-line tool with `argparse`
- Testing algorithms with `unittest`

## 🛠️ Built With

![skills](https://skillicons.dev/icons?i=python,git,github,vscode)

## 👤 Author

**Hemanth** · B.Tech, VIT Bhopal

[![GitHub](https://img.shields.io/badge/GitHub-YOUR--USERNAME-181717?style=flat-square&logo=github)](https://github.com/YOUR-USERNAME)
[![Email](https://img.shields.io/badge/Email-pentakotahemanth08@gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:pentakotahemanth08@gmail.com)

<div align="center">

⭐ If this helped you understand graphs, give it a star!

![footer](https://capsule-render.vercel.app/api?type=waving&color=0:FFD43B,100:3776AB&height=100&section=footer)

</div>
