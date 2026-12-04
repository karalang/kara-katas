# LeetCode #3311 -- Python mirror of grid.kara: a corner of the fewest
# neighbours, the first row walked from it to the unplaced neighbour of
# fewest neighbours until a node with as few as the corner closes it,
# and each later row the unplaced neighbours of the row above.


def construct_grid_layout(n, edges):
    near = [[] for _ in range(n)]
    for a, b in edges:
        near[a].append(b)
        near[b].append(a)
    corner = 0
    for x in range(n):
        if len(near[x]) < len(near[corner]):
            corner = x
    placed = [False] * n
    row = [corner]
    placed[corner] = True
    x = corner
    while True:
        nxt = -1
        for y in near[x]:
            if not placed[y] and (nxt < 0 or len(near[y]) < len(near[nxt])):
                nxt = y
        x = nxt
        row.append(x)
        placed[x] = True
        if len(near[x]) == len(near[corner]):
            break
    grid = [row]
    width = len(row)
    for _ in range(1, n // width):
        below = []
        for x in grid[-1]:
            for y in near[x]:
                if not placed[y]:
                    placed[y] = True
                    below.append(y)
                    break
        grid.append(below)
    return grid


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def transform(grid, turn, flip):
    out = [row[:] for row in grid]
    for _ in range(turn):
        rows, cols = len(out), len(out[0])
        out = [[out[rows - 1 - r][c] for r in range(rows)] for c in range(cols)]
    if flip:
        for row in out:
            row.reverse()
    return out


def canonical(grid):
    if not grid or any(len(row) != len(grid[0]) or not row for row in grid):
        return [row[:] for row in grid]
    best = None
    for turn in range(4):
        for flip in (False, True):
            g = transform(grid, turn, flip)
            if len(g) > len(g[0]):
                continue
            flat = [x for row in g for x in row]
            if best is None or flat < [x for row in best for x in row]:
                best = g
    return best


def valid(n, edges, grid):
    joined = {min(a, b) * n + max(a, b) for a, b in edges}
    seen = [False] * n
    placed = 0
    sides = 0
    if any(len(row) != len(grid[0]) for row in grid):
        return False
    rows = len(grid)
    for r in range(rows):
        cols = len(grid[r])
        for c in range(cols):
            x = grid[r][c]
            if x < 0 or x >= n or seen[x]:
                return False
            seen[x] = True
            placed += 1
            beside = []
            if c + 1 < cols:
                beside.append(grid[r][c + 1])
            if r + 1 < rows:
                beside.append(grid[r + 1][c])
            for y in beside:
                sides += 1
                if min(x, y) * n + max(x, y) not in joined:
                    return False
    return placed == n and sides == len(edges)


def layout(rows, cols, seed):
    n = rows * cols
    label = list(range(n))
    for i in range(n - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        label[i], label[j] = label[j], label[i]
    edges = []
    for r in range(rows):
        for c in range(cols):
            x = label[r * cols + c]
            if c + 1 < cols:
                edges.append([x, label[r * cols + c + 1]])
            if r + 1 < rows:
                edges.append([x, label[(r + 1) * cols + c]])
    for i in range(len(edges) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        edges[i], edges[j] = edges[j], edges[i]
    for e in edges:
        if next_random(seed) % 2 == 1:
            e[0], e[1] = e[1], e[0]
    return edges


def fold(check, grid):
    for row in grid:
        for x in row:
            check = (check * 31 + x + 1) % 1000000007
        check = (check * 31 + len(row)) % 1000000007
    return (check * 31 + len(grid)) % 1000000007


def show(grid):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in row) + "]" for row in grid) + "]"


def main():
    examples = [
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]]),
        (5, [[0, 1], [1, 3], [2, 3], [2, 4]]),
        (9, [[0, 1], [0, 4], [0, 5], [1, 7], [2, 3], [2, 4], [2, 5], [3, 6], [4, 6], [4, 7], [6, 8], [7, 8]]),
        (2, [[1, 0]]),
        (4, [[3, 1], [1, 0], [0, 2], [2, 3]]),
    ]
    for n, edges in examples:
        grid = construct_grid_layout(n, edges)
        print(f"{show(canonical(grid))} {str(valid(n, edges, grid)).lower()}")
    seed = [3311]
    lines = []
    for rows, cols in [(1, 50000), (2, 25000), (200, 250)]:
        edges = layout(rows, cols, seed)
        grid = construct_grid_layout(rows * cols, edges)
        fit = str(valid(rows * cols, edges, grid)).lower()
        lines.append(f"{rows}x{cols} {fit} checksum {fold(0, canonical(grid))}")
    print("; ".join(lines))
    fits = 0
    check = 0
    tried = 0
    while tried < 2000:
        rows = 1 + next_random(seed) % 6
        cols = 1 + next_random(seed) % 8
        if rows * cols < 2:
            continue
        tried += 1
        edges = layout(rows, cols, seed)
        grid = construct_grid_layout(rows * cols, edges)
        if valid(rows * cols, edges, grid):
            fits += 1
        check = fold(check, canonical(grid))
    print(f"2000 random grids: {fits} laid out, checksum {check}")


main()
