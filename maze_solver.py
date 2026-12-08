import tkinter as tk
from tkinter import messagebox
from collections import deque

# 0 = open path, 1 = wall
maze = [
    [0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,0,1,1,1,1,0],
    [0,0,0,1,0,0,0,0,1,0],
    [1,1,0,1,1,1,1,0,1,0],
    [0,0,0,0,0,0,1,0,0,0],
    [0,1,1,1,1,0,1,1,1,0],
    [0,0,0,0,1,0,0,0,1,0],
    [1,1,1,0,1,1,1,0,1,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,0]
]

ROWS = len(maze)
COLS = len(maze[0])
CELL = 40
start = (0, 0)
end = (9, 9)

root = tk.Tk()
root.title("Maze Solver - DFS and BFS")

canvas = tk.Canvas(root, width=COLS * CELL, height=ROWS * CELL)
canvas.pack(pady=10)

def draw_maze(path=None):
    if path is None:
        path = []
    canvas.delete("all")
    path_set = set(path)

    for r in range(ROWS):
        for c in range(COLS):
            x1, y1 = c * CELL, r * CELL
            x2, y2 = x1 + CELL, y1 + CELL

            if maze[r][c] == 1:
                color = "black"
            else:
                color = "white"

            if (r, c) in path_set:
                color = "yellow"
            if (r, c) == start:
                color = "green"
            if (r, c) == end:
                color = "red"

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="gray"
            )

def get_neighbors(node):
    r, c = node
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    neighbors = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if (0 <= nr < ROWS and 0 <= nc < COLS
                and maze[nr][nc] == 0):
            neighbors.append((nr, nc))

    return neighbors

def reconstruct_path(parent, node):
    path = []
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]

def bfs():
    queue = deque([start])
    parent = {start: None}
    visited = {start}

    while queue:
        current = queue.popleft()
        if current == end:
            return reconstruct_path(parent, end)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return None

def dfs():
    stack = [start]
    parent = {start: None}
    visited = {start}

    while stack:
        current = stack.pop()
        if current == end:
            return reconstruct_path(parent, end)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return None

def solve_bfs():
    path = bfs()
    if path:
        draw_maze(path)
        messagebox.showinfo(
            "BFS Result",
            f"Path found using BFS!\nPath length: {len(path)} cells"
        )
    else:
        messagebox.showerror("BFS Result", "No path found!")

def solve_dfs():
    path = dfs()
    if path:
        draw_maze(path)
        messagebox.showinfo(
            "DFS Result",
            f"Path found using DFS!\nPath length: {len(path)} cells"
        )
    else:
        messagebox.showerror("DFS Result", "No path found!")

def reset():
    draw_maze()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Solve using BFS",
    command=solve_bfs, bg="lightblue"
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame, text="Solve using DFS",
    command=solve_dfs, bg="lightgreen"
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame, text="Reset",
    command=reset, bg="lightgray"
).pack(side=tk.LEFT, padx=5)

draw_maze()
root.mainloop()
