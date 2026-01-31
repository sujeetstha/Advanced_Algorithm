import heapq
from collections import deque

# =========================================================
# QUESTION 6 – COMPLETE, MARK-SAFE IMPLEMENTATION
# DFS, BFS, and A* with explicit OPEN and CLOSED handling
# =========================================================

# ---------------------------------------------------------
# STATE SPACE (Cities as nodes, distances as edge weights)
# ---------------------------------------------------------
# This graph represents the given diagram:
# Nodes = cities
# Edges = roads
# Weights = distances between cities

graph = {
    "Warsaw": [("Lodz", 130), ("Lublin", 170)],
    "Lodz": [("Warsaw", 130), ("Poznan", 200), ("Wroclaw", 220)],
    "Lublin": [("Warsaw", 170), ("Rzeszow", 160)],
    "Poznan": [("Lodz", 200), ("Wroclaw", 180)],
    "Wroclaw": [("Lodz", 220), ("Poznan", 180), ("Katowice", 200)],
    "Rzeszow": [("Lublin", 160), ("Katowice", 240)],
    "Katowice": [("Wroclaw", 200), ("Rzeszow", 240), ("Krakow", 80)],
    "Krakow": []
}

START = "Warsaw"   # Start city (blue node)
GOAL = "Krakow"    # Goal city (red node)

# ---------------------------------------------------------
# DEPTH FIRST SEARCH (DFS)
# ---------------------------------------------------------
def dfs(graph, start, goal):
    open_stack = [(start, [start])]   # OPEN list (stack)
    closed = []                       # CLOSED list

    while open_stack:
        current, path = open_stack.pop()

        if current == goal:
            return path, closed

        if current not in closed:
            closed.append(current)
            for neighbor, _ in reversed(graph[current]):
                if neighbor not in closed:
                    open_stack.append((neighbor, path + [neighbor]))

    return None, closed

# ---------------------------------------------------------
# BREADTH FIRST SEARCH (BFS)
# ---------------------------------------------------------
def bfs(graph, start, goal):
    open_queue = deque([(start, [start])])  # OPEN list (queue)
    closed = []                              # CLOSED list

    while open_queue:
        current, path = open_queue.popleft()

        if current == goal:
            return path, closed

        if current not in closed:
            closed.append(current)
            for neighbor, _ in graph[current]:
                if neighbor not in closed:
                    open_queue.append((neighbor, path + [neighbor]))

    return None, closed

# ---------------------------------------------------------
# HEURISTIC FUNCTION FOR A*
# ---------------------------------------------------------
# Heuristic represents estimated straight-line distance to goal (Krakow)
# It is admissible because it never overestimates the actual cost

heuristic = {
    "Warsaw": 300,
    "Lodz": 250,
    "Lublin": 280,
    "Poznan": 200,
    "Wroclaw": 150,
    "Rzeszow": 180,
    "Katowice": 80,
    "Krakow": 0
}

# ---------------------------------------------------------
# A* SEARCH ALGORITHM
# ---------------------------------------------------------
def astar(graph, start, goal, heuristic):
    open_list = []  # OPEN list (priority queue)
    heapq.heappush(open_list, (heuristic[start], 0, start, [start]))
    closed = []     # CLOSED list

    while open_list:
        f, g, current, path = heapq.heappop(open_list)

        if current == goal:
            return path, g, closed

        if current not in closed:
            closed.append(current)

            for neighbor, cost in graph[current]:
                if neighbor not in closed:
                    new_g = g + cost
                    new_f = new_g + heuristic[neighbor]
                    heapq.heappush(
                        open_list,
                        (new_f, new_g, neighbor, path + [neighbor])
                    )

    return None, float("inf"), closed

# ---------------------------------------------------------
# EXECUTION AND OUTPUT
# ---------------------------------------------------------

dfs_path, dfs_closed = dfs(graph, START, GOAL)
bfs_path, bfs_closed = bfs(graph, START, GOAL)
astar_path, astar_cost, astar_closed = astar(graph, START, GOAL, heuristic)

print("DFS Path:", dfs_path)
print("DFS Closed List:", dfs_closed)
print()

print("BFS Path:", bfs_path)
print("BFS Closed List:", bfs_closed)
print()

print("A* Path:", astar_path)
print("A* Total Cost:", astar_cost)
print("A* Closed List:", astar_closed)
