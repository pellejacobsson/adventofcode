import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from collections import deque, defaultdict

    return defaultdict, deque


@app.cell
def _(defaultdict):
    def read_input(filename):
        with open(filename, "r") as f:
            neighbors = defaultdict(set)
            for line in f:
                s, ds = line.strip().split("-")
                ds = [int(x) for x in ds.split(",")]
                s = int(s)
                for d in ds:
                    neighbors[s].add(d)
                    neighbors[d].add(s)
        return neighbors

    return (read_input,)


@app.cell
def _(deque, read_input):
    def bfs(start, neighbors, wall_nodes):
        dist = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node in wall_nodes:
                return dist[node]
            for neighbor in neighbors[node]:
                if neighbor not in dist:
                    dist[neighbor] = dist[node] + 1
                    queue.append(neighbor)
        return None

    def calc_dist(start, goal, neighbors):
        dist = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node == goal:
                return dist[node]
            for neighbor in neighbors[node]:
                if neighbor not in dist:
                    dist[neighbor] = dist[node] + 1
                    queue.append(neighbor)
        return None

    def find_path(start, goal, neighbors):
        parent = {start: None}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node == goal:
                path = []
                while node is not None:
                    path.append(node)
                    node = parent[node]
                return path[::-1]
            for neighbor in neighbors[node]:
                if neighbor not in parent:
                    parent[neighbor] = node
                    queue.append(neighbor)
        return None

    def part1(filename):
        neighbors = read_input(filename)
        wall_nodes = [n for n, e in neighbors.items() if len(e) == 3]
        inner_nodes = [n for n, e in neighbors.items() if len(e) == 4]

        max_dist = 0
        max_node = None
        for node in inner_nodes:
            dist = bfs(node, neighbors, wall_nodes)
            if dist > max_dist:
                max_dist = dist
                max_node = node
        return max_node

    return calc_dist, part1


@app.cell
def _(part1):
    part1("06_input.txt")


@app.cell
def _(calc_dist):
    def calc_coords(neighbors):
        side = 40
        nodes = set(neighbors.keys())
        corner_nodes = [n for n, e in neighbors.items() if len(e) == 2]
        corner1 = corner_nodes[0]
        c2_ix = min([(n, calc_dist(corner_nodes[0], corner_nodes[n], neighbors)) for n in range(1, 4)], key=lambda x: x[1])[0]
        corner2 = corner_nodes[c2_ix]

        coords = {}
        for node in nodes:
            d1 = calc_dist(node, corner1, neighbors)
            d2 = calc_dist(node, corner2, neighbors)
            x = (d1 - d2 + side) // 2
            y = d1 - x
            coords[node] = (x, y)

        return coords

    return (calc_coords,)


@app.cell
def _(calc_coords, read_input):
    pos = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    neighbors = read_input("06_input.txt")
    coords = calc_coords(neighbors)
    return (coords,)


@app.cell
def _(coords):
    coords[1], coords[2], coords[3]


@app.cell
def _(coords):
    coords_real = {k: (v[0] + 20, v[1] + 26) for k, v in coords.items()}
    return (coords_real,)


@app.cell
def _(coords_real):
    coords_real[1], coords_real[2], coords_real[3]


@app.cell
def _(coords_real):
    x, y = coords_real[2026]
    print(f"{x},{y}")


if __name__ == "__main__":
    app.run()
