# LeetCode #3311 -- the bench, in Python, the same as grid.kara: a
# corner of the fewest neighbours, the first row walked from it to the
# unplaced neighbour of fewest neighbours until a node with as few as
# the corner closes it, and each later row the unplaced neighbours of
# the row above.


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
    return edges


def main():
    # 18 grids of 50000 nodes, the constraints' most, three of each shape
    # from 1 by 50000 to 200 by 250, labels shuffled and edges in a random
    # order, all drawn before any is answered
    seed = [3311]
    shapes = [(1, 50000), (2, 25000), (10, 5000), (50, 1000), (100, 500), (200, 250)]
    cases = []
    for _ in range(3):
        for rows, cols in shapes:
            cases.append((rows * cols, layout(rows, cols, seed)))
    check = 0
    cells = 0
    for n, edges in cases:
        grid = construct_grid_layout(n, edges)
        for row in grid:
            for x in row:
                check = (check * 31 + x + 1) % 1000000007
            cells += len(row)
    print(f"{len(cases)} grids of 50000 nodes: {cells} cells, checksum {check}")


main()
