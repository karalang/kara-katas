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


def main():
    rounds = 10000
    grids = [[['B' if (bits >> (3 * i + j)) & 1 == 1 else 'W' for j in range(3)] for i in range(3)] for bits in range(512)]
    check = 0
    for round in range(rounds):
        for bits, g in enumerate(grids):
            if can_make_square(g):
                check = (check * 31 + (bits + round) % 512 + 1) % 1000000007
    print(f"512 grids, {rounds} rounds: checksum {check}")


main()
