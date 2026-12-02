# LeetCode #3127 -- the ★ arm's mirror: each of the four 2 x 2 squares has
# its black cells counted; one change makes it one colour unless it is
# two and two.


def can_make_square(grid):
    for i in range(2):
        for j in range(2):
            black = 0
            for di, dj in [(0, 0), (0, 1), (1, 0), (1, 1)]:
                if grid[i + di][j + dj] == 'B':
                    black += 1
            if black != 2:
                return True
    return False


def grid(bits):
    return [['B' if (bits >> (3 * i + j)) & 1 == 1 else 'W' for j in range(3)] for i in range(3)]


def shown(b):
    return "true" if b else "false"


def main():
    first = [['B', 'W', 'B'], ['B', 'W', 'W'], ['B', 'W', 'B']]
    second = [['B', 'W', 'B'], ['W', 'B', 'W'], ['B', 'W', 'B']]
    third = [['B', 'W', 'B'], ['B', 'W', 'W'], ['B', 'W', 'W']]
    print(f"{shown(can_make_square(first))} {shown(can_make_square(second))} {shown(can_make_square(third))}")
    grids = [grid(bits) for bits in range(512)]
    count = 0
    check = 0
    for _ in range(200):
        for bits, g in enumerate(grids):
            if can_make_square(g):
                count += 1
                check = (check * 31 + bits + 1) % 1000000007
    print(f"512 grids, 200 rounds: {count} can be made, checksum {check}")


main()
