import tkinter as tk
from tkinter import ttk, messagebox
import math
import heapq
from collections import defaultdict

# -----------------------------
# Data Structures
# -----------------------------
nodes = {}          # node_id -> (x, y)
edges = []          # (u, v, weight)
vulnerable_edges = set()
disabled_nodes = set()
node_id = 0

# -----------------------------
# Utility Functions
# -----------------------------
def distance(a, b):
    return round(math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2), 2)

def build_graph(ignore_vulnerable=False):
    graph = defaultdict(list)
    for u, v, w in edges:
        if u in disabled_nodes or v in disabled_nodes:
            continue
        if ignore_vulnerable and (u, v) in vulnerable_edges:
            continue
        graph[u].append((v, w))
        graph[v].append((u, w))
    return graph

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Emergency Network Simulator")
root.geometry("1200x700")

canvas = tk.Canvas(root, bg="white", width=850, height=700)
canvas.pack(side=tk.LEFT, fill=tk.BOTH)

panel = tk.Frame(root)
panel.pack(side=tk.RIGHT, fill=tk.Y, padx=10)

# -----------------------------
# Node & Edge Drawing
# -----------------------------
def add_node(event):
    global node_id
    x, y = event.x, event.y
    nodes[node_id] = (x, y)
    canvas.create_oval(x-12, y-12, x+12, y+12, fill="blue", tags=f"n{node_id}")
    canvas.create_text(x, y-18, text=str(node_id))
    update_dropdowns()
    node_id += 1

canvas.bind("<Button-1>", add_node)

def draw_edge(u, v, color="black", width=2):
    x1, y1 = nodes[u]
    x2, y2 = nodes[v]
    canvas.create_line(x1, y1, x2, y2, fill=color, width=width)
    canvas.create_text((x1+x2)//2, (y1+y2)//2, text=distance(nodes[u], nodes[v]))

def redraw():
    canvas.delete("all")
    for nid, (x, y) in nodes.items():
        color = "red" if nid in disabled_nodes else "blue"
        canvas.create_oval(x-12, y-12, x+12, y+12, fill=color)
        canvas.create_text(x, y-18, text=str(nid))
    for u, v, w in edges:
        draw_edge(u, v)

# -----------------------------
# Dropdown Handling
# -----------------------------
selected_u = tk.StringVar()
selected_v = tk.StringVar()

def update_dropdowns():
    menu_u['menu'].delete(0, 'end')
    menu_v['menu'].delete(0, 'end')
    for n in nodes:
        menu_u['menu'].add_command(label=n, command=lambda v=n: selected_u.set(v))
        menu_v['menu'].add_command(label=n, command=lambda v=n: selected_v.set(v))

def add_edge():
    u, v = selected_u.get(), selected_v.get()
    if u == "" or v == "" or u == v:
        messagebox.showerror("Error", "Select two different nodes")
        return
    u, v = int(u), int(v)
    w = distance(nodes[u], nodes[v])
    edges.append((u, v, w))
    redraw()

# -----------------------------
# Q1: Dynamic MST (Kruskal)
# -----------------------------
def generate_mst():
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    mst = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if find(u) != find(v):
            parent[find(u)] = find(v)
            mst.append((u, v))
    redraw()
    for u, v in mst:
        draw_edge(u, v, "green", 4)

# -----------------------------
# Q2: Reliable Path (Dijkstra)
# -----------------------------
def dijkstra(start, end):
    graph = build_graph(ignore_vulnerable=True)
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)
        if node == end:
            return path, cost
        if node in visited:
            continue
        visited.add(node)
        for nxt, w in graph[node]:
            if nxt not in visited:
                heapq.heappush(pq, (cost+w, nxt, path+[nxt]))
    return None, None

def find_reliable_path():
    u, v = selected_u.get(), selected_v.get()
    if u == "" or v == "":
        return
    path, cost = dijkstra(int(u), int(v))
    if not path:
        messagebox.showinfo("Result", "No reliable path found")
        return
    redraw()
    for i in range(len(path)-1):
        draw_edge(path[i], path[i+1], "red", 4)
    messagebox.showinfo("Path Cost", f"Total Cost: {cost}")

# -----------------------------
# Q3: Command Tree Optimizer
# -----------------------------
class TreeNode:
    def __init__(self, v):
        self.v = v
        self.left = self.right = None

def build_balanced(vals):
    if not vals:
        return None
    mid = len(vals)//2
    root = TreeNode(vals[mid])
    root.left = build_balanced(vals[:mid])
    root.right = build_balanced(vals[mid+1:])
    return root

def draw_tree(root, x, y, dx):
    if not root:
        return
    canvas.create_oval(x-15, y-15, x+15, y+15, fill="orange")
    canvas.create_text(x, y, text=str(root.v))
    if root.left:
        canvas.create_line(x, y, x-dx, y+80)
        draw_tree(root.left, x-dx, y+80, dx//2)
    if root.right:
        canvas.create_line(x, y, x+dx, y+80)
        draw_tree(root.right, x+dx, y+80, dx//2)

def optimize_tree():
    redraw()
    root = build_balanced(sorted(nodes.keys()))
    draw_tree(root, 650, 50, 200)

# -----------------------------
# Q4: Failure Simulation
# -----------------------------
def disable_node():
    if selected_u.get() == "":
        return
    disabled_nodes.add(int(selected_u.get()))
    redraw()

# -----------------------------
# Bonus: Graph Coloring
# -----------------------------
def graph_coloring():
    colors = ["red", "green", "blue", "purple"]
    node_color = {}
    for n in nodes:
        used = {node_color[v] for u,v,w in edges if u==n and v in node_color}
        for c in colors:
            if c not in used:
                node_color[n] = c
                break
    redraw()
    for n, (x,y) in nodes.items():
        canvas.create_oval(x-12, y-12, x+12, y+12, fill=node_color[n])

# -----------------------------
# Controls
# -----------------------------
tk.Label(panel, text="Node 1").pack()
menu_u = ttk.OptionMenu(panel, selected_u, "")
menu_u.pack()

tk.Label(panel, text="Node 2").pack()
menu_v = ttk.OptionMenu(panel, selected_v, "")
menu_v.pack()

tk.Button(panel, text="Add Edge", command=add_edge).pack(pady=4)
tk.Button(panel, text="Generate MST", command=generate_mst).pack(pady=4)
tk.Button(panel, text="Find Reliable Path", command=find_reliable_path).pack(pady=4)
tk.Button(panel, text="Optimize Command Tree", command=optimize_tree).pack(pady=4)
tk.Button(panel, text="Disable Node", command=disable_node).pack(pady=4)
tk.Button(panel, text="Graph Coloring (Bonus)", command=graph_coloring).pack(pady=4)

root.mainloop()
