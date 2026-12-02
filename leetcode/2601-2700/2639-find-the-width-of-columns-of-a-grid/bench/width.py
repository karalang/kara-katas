"""LeetCode #2639: Find the Width of Columns of a Grid -- the ★ arm in
Python, benched: each number's digits counted by dividing by 10, one more
for a minus sign, the longest in each column, and the same workload as
width.kara."""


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
        for j in range(len(row)):
            widths[j] = max(widths[j], length(row[j]))
    return widths


def main():
    seed = 2639

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def number():
        digits = next_random() % 9 + 1
        bound = 10 ** digits
        hi = next_random()
        x = (hi * 32768 + next_random()) % bound
        return x if next_random() % 2 == 0 else -x

    n = 200
    grid = [[number() for _ in range(n)] for _ in range(n)]
    check = 0
    for pass_ in range(1000):
        for _ in range(50):
            i = next_random() % n
            j = next_random() % n
            grid[i][j] = number()
        total = sum(find_column_width(grid))
        check = (check * 31 + total + pass_) % 1000000007
    print(f"1000 passes over a 200 by 200 grid: checksum {check}")


if __name__ == "__main__":
    main()
