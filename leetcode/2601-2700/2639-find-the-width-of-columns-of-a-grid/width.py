"""LeetCode #2639: Find the Width of Columns of a Grid -- the Python mirror
of the ★ arm: each number's digits counted by dividing by 10, one more
for a minus sign, and the longest in each column."""


def length(x):
    digits = 1
    rest = abs(x) // 10
    while rest > 0:
        digits += 1
        rest //= 10
    return digits + 1 if x < 0 else digits


def find_column_width(grid):
    widths = [0] * len(grid[0])
    for row in grid:
        for j, x in enumerate(row):
            widths[j] = max(widths[j], length(x))
    return widths


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    return str(v)


def main():
    fixed = [
        [[1], [22], [333]],
        [[-15, 1, 3], [15, 7, 12], [5, 6, -2]],
        [[0]],
        [[-1000000000, 1000000000]],
        [[-9], [10]],
        [[7, -7, 70, -70]],
    ]
    for grid in fixed:
        print(f"{show(grid)} -> {show(find_column_width(grid))}")
    seed = [2639]
    for count, most in [(2000, 5), (3, 100)]:
        total = 0
        check = 0
        for _ in range(count):
            m = most if count == 3 else next_random(seed) % most + 1
            n = most if count == 3 else next_random(seed) % most + 1
            grid = []
            for _ in range(m):
                row = []
                for _ in range(n):
                    digits = next_random(seed) % 9 + 1
                    bound = 10 ** digits
                    hi = next_random(seed)
                    x = (hi * 32768 + next_random(seed)) % bound
                    row.append(x if next_random(seed) % 2 == 0 else -x)
                grid.append(row)
            for w in find_column_width(grid):
                total += w
                check = (check * 31 + w) % 1000000007
        print(f"{count} grids of up to {most} by {most}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
