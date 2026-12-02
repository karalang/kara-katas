# LeetCode #3030: Find the Grid of Region Average -- the bench twin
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


def main():
    count, side, rounds = 10, 500, 3
    seed = 3030

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = [[[(i * 2 + j * 3 + nr() % 8) % 256 for j in range(side)] for i in range(side)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for image in cases:
            for row in result_grid(image, 10):
                for v in row:
                    check = (check * 31 + v + rnd) % 1000000007
    print(f"{count} images of {side} by {side}, {rounds} rounds: checksum {check}")


main()
