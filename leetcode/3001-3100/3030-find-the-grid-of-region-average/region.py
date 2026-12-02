# LeetCode #3030: Find the Grid of Region Average -- the Python mirror
# of region.kara: every 3 by 3 window tried, its average added to each
# cell of a region, and a cell with any region given its sum over its
# count, rounded down.


def result_grid(image, threshold):
    m, n = len(image), len(image[0])
    total_at = [[0] * n for _ in range(m)]
    count = [[0] * n for _ in range(m)]
    for i in range(m - 2):
        for j in range(n - 2):
            region = True
            total = 0
            for r in range(i, i + 3):
                for c in range(j, j + 3):
                    total += image[r][c]
                    if c + 1 < j + 3 and abs(image[r][c] - image[r][c + 1]) > threshold:
                        region = False
                    if r + 1 < i + 3 and abs(image[r][c] - image[r + 1][c]) > threshold:
                        region = False
            if region:
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        total_at[r][c] += total // 9
                        count[r][c] += 1
    result = [row[:] for row in image]
    for r in range(m):
        for c in range(n):
            if count[r][c] > 0:
                result[r][c] = total_at[r][c] // count[r][c]
    return result


def fold_grid(grid, check):
    total = 0
    for row in grid:
        for v in row:
            total += v
            check = (check * 31 + v) % 1000000007
    return total, check


def main():
    print(result_grid([[5, 6, 7, 10], [8, 9, 10, 10], [11, 12, 13, 10]], 3))
    print(result_grid([[10, 20, 30], [15, 25, 35], [20, 30, 40], [25, 35, 45]], 12))
    print(result_grid([[5, 6, 7], [8, 9, 10], [11, 12, 13]], 1))
    slope = [[(i * 3 + j * 5) % 256 for j in range(500)] for i in range(500)]
    big, check = fold_grid(result_grid(slope, 10), 0)
    print(f"{big} {check}")
    seed = 3030

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(2000):
        top = [5, 21, 256][nr() % 3]
        m = 3 + nr() % 10
        n = 3 + nr() % 10
        image = [[nr() % top for _ in range(n)] for _ in range(m)]
        threshold = nr() % (top // 2 + 1)
        t, check = fold_grid(result_grid(image, threshold), check)
        total += t
    print(f"2000 random images: cells sum {total}, checksum {check}")


main()
