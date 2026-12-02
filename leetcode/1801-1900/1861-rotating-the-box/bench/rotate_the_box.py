# LeetCode #1861: Rotating the Box -- the bench in Python: the ★ arm over
# 200 calls on 10 boxes of 500 by 500 places, each a stone, an obstacle or
# empty at random, built once, each call's box drawn from the checksum so
# far. Each call is handed the box itself, not a copy.


def rotate_the_box(grid):
    m = len(grid)
    n = len(grid[0])
    out = [["."] * m for _ in range(n)]
    for i in range(m):
        land = n - 1
        for j in range(n - 1, -1, -1):
            c = grid[i][j]
            if c == "*":
                out[j][m - 1 - i] = "*"
                land = j - 1
            elif c == "#":
                out[land][m - 1 - i] = "#"
                land -= 1
    return out


seed = 1861


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    boxes = []
    for b in range(10):
        walls = 2 + b
        g = []
        for _ in range(500):
            row = []
            for _ in range(500):
                r = next_random() % (walls * 2)
                row.append("*" if r == 0 else "#" if r % 2 == 0 else ".")
            g.append(row)
        boxes.append(g)
    check = 0
    for call in range(200):
        out = rotate_the_box(boxes[(check * 7 + call) % 10])
        at = (check + call) % 500
        for c in out[at]:
            check = (check * 31 + ord(c)) % 1000000007
    print(f"200 calls: checksum {check}")


main()
