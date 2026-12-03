# LeetCode #2596: Check Knight Tour Configuration -- a Python mirror of
# the ★ arm (knight.kara): every step's cell recorded by its number, then
# each pair of steps checked to be a knight's move apart, and the tour
# started in the top-left corner. Prints the same output as every arm.


def check_valid_grid(grid):
    if grid[0][0] != 0:
        return False
    n = len(grid)
    places = [(0, 0)] * (n * n)
    for r in range(n):
        for c in range(n):
            places[grid[r][c]] = (r, c)
    for step in range(1, n * n):
        r0, c0 = places[step - 1]
        r1, c1 = places[step]
        if abs(r1 - r0) * abs(c1 - c0) != 2:
            return False
    return True


# ---- test harness ---------------------------------------------------------

seed = 2596
JUMPS = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def board(cells, n):
    return [cells[r * n:(r + 1) * n] for r in range(n)]


def free_around(grid, r, c):
    n = len(grid)
    return sum(1 for dr, dc in JUMPS if 0 <= r + dr < n and 0 <= c + dc < n and grid[r + dr][c + dc] < 0)


def tour(n):
    while True:
        grid = [[-1] * n for _ in range(n)]
        grid[0][0] = 0
        r = c = 0
        stuck = False
        for step in range(1, n * n):
            best = -1
            nxt = (0, 0)
            for dr, dc in JUMPS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] < 0:
                    key = free_around(grid, nr, nc) * 1000 + next_random() % 1000
                    if best < 0 or key < best:
                        best = key
                        nxt = (nr, nc)
            if best < 0:
                stuck = True
                break
            r, c = nxt
            grid[r][c] = step
        if not stuck:
            return grid


def transposed(grid):
    n = len(grid)
    return [[grid[c][r] for c in range(n)] for r in range(n)]


def swapped(grid, a, b):
    return [[b if v == a else a if v == b else v for v in row] for row in grid]


def show(grid):
    return "[" + ", ".join("[" + ", ".join(str(v) for v in row) + "]" for row in grid) + "]"


def flag(b):
    return "true" if b else "false"


def main():
    first = board([0, 11, 16, 5, 20, 17, 4, 19, 10, 15, 12, 1, 8, 21, 6, 3, 18, 23, 14, 9, 24, 13, 2, 7, 22], 5)
    second = board([0, 3, 6, 5, 8, 1, 2, 7, 4], 3)
    print(f"{show(first)} -> {flag(check_valid_grid(first))}")
    print(f"{show(second)} -> {flag(check_valid_grid(second))}")
    print(f"first transposed -> {flag(check_valid_grid(transposed(first)))}")
    print(f"first, steps 23 and 24 swapped -> {flag(check_valid_grid(swapped(first, 23, 24)))}")
    for n in range(5, 8):
        last = n * n - 1
        valid = [0] * 6
        check = 0
        for _ in range(40):
            grid = tour(n)
            a = next_random() % (last + 1)
            b = next_random() % (last + 1)
            k = next_random() % last
            turned = [[grid[n - 1 - r][n - 1 - c] for c in range(n)] for r in range(n)]
            backwards = [[last - v for v in row] for row in grid]
            asks = [grid, transposed(grid), swapped(grid, a, b), swapped(grid, k, k + 1), turned, backwards]
            for i in range(6):
                answer = check_valid_grid(asks[i])
                if answer:
                    valid[i] += 1
                check = (check * 3 + (2 if answer else 1)) % 1000000007
        print(f"{n} by {n}, 40 tours: valid as is, transposed, two swapped, k and k + 1 swapped, turned, backwards [{', '.join(map(str, valid))}], checksum {check}")
    valid = 0
    check = 0
    for n in range(3, 8):
        for _ in range(100):
            cells = list(range(n * n))
            for i in range(n * n - 1, 1, -1):
                j = next_random() % i + 1
                cells[i], cells[j] = cells[j], cells[i]
            answer = check_valid_grid(board(cells, n))
            if answer:
                valid += 1
            check = (check * 3 + (2 if answer else 1)) % 1000000007
    print(f"500 shuffles, step 0 in the corner: {valid} valid, checksum {check}")


main()
