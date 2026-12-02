# LeetCode #2684: Maximum Number of Moves in a Grid -- benchmark. The ★
# arm's walk: the rows the walk can stand on carried a column at a time.
# The same workload as moves.kara, moves.rs, moves.c and go-seq/main.go.


def max_moves(grid):
    m, n = len(grid), len(grid[0])
    here = [True] * m
    moves = 0
    for c in range(n - 1):
        nxt = [False] * m
        any_ = False
        for r in range(m):
            if here[r]:
                for nr in (r - 1, r, r + 1):
                    if 0 <= nr < m and grid[nr][c + 1] > grid[r][c]:
                        nxt[nr] = True
                        any_ = True
        if not any_:
            break
        here = nxt
        moves += 1
    return moves


seed = 2684


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    m = n = 300
    grid = [[4 * c + next_random() % 6 for c in range(n)] for _ in range(m)]
    check = 0
    for p in range(600):
        for _ in range(300):
            r = next_random() % m
            c = next_random() % n
            grid[r][c] = 4 * c + next_random() % 6
        check = (check * 1009 + max_moves(grid) + p) % 1000000007
    print(f"600 passes over a 300 by 300 grid: checksum {check}")


main()
