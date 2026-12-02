# LeetCode #2684: Maximum Number of Moves in a Grid -- the mirror of
# moves.kara. The rows the walk can stand on are carried a column at a
# time, each next row reachable from a row one up, level or one down with
# a smaller value; the moves are the columns reached past the first.


def max_moves(grid):
    m, n = len(grid), len(grid[0])
    here = [True] * m
    moves = 0
    for c in range(n - 1):
        nxt = [False] * m
        for r in range(m):
            if here[r]:
                for nr in (r - 1, r, r + 1):
                    if 0 <= nr < m and grid[nr][c + 1] > grid[r][c]:
                        nxt[nr] = True
        if not any(nxt):
            break
        here = nxt
        moves += 1
    return moves


seed = 2684


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(g):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in r) + "]" for r in g) + "]"


def main():
    fixed = [
        [[2, 4, 3, 5], [5, 4, 9, 3], [3, 4, 2, 11], [10, 9, 13, 15]],
        [[3, 2, 4], [2, 1, 9], [1, 1, 7]],
        [[1, 2, 3, 4]],
        [[5], [1], [3]],
        [[1, 5, 1], [9, 2, 6]],
        [[4, 3, 2, 1], [1, 2, 3, 4]],
    ]
    for g in fixed:
        print(f"{show(g)} -> {max_moves(g)}")
    for count, most, top in [(2000, 6, 12), (3, 40, 1000000)]:
        total = check = 0
        for _ in range(count):
            m = most if count == 3 else next_random() % most + 1
            n = most if count == 3 else next_random() % most + 1
            g = [[(next_random() * 32768 + next_random()) % top + 1 for _ in range(n)] for _ in range(m)]
            a = max_moves(g)
            total += a
            check = (check * 1009 + a + 1) % 1000000007
        print(f"{count} grids of up to {most} by {most}: total {total}, checksum {check}")


main()
