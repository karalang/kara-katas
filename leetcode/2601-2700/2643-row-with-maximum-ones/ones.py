# LeetCode #2643: Row With Maximum Ones -- Python mirror of the ★ arm.
# Each row's ones are counted by summing it, and a row is kept only when
# its count is strictly larger, so a tie keeps the earlier row.


def row_and_maximum_ones(mat):
    best_row, best = 0, -1
    for i, row in enumerate(mat):
        ones = sum(row)
        if ones > best:
            best_row, best = i, ones
    return [best_row, best]


def show(mat):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in r) + "]" for r in mat) + "]"


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    fixed = [
        [[0, 1], [1, 0]],
        [[0, 0, 0], [0, 1, 1]],
        [[0, 0], [1, 1], [0, 0]],
        [[0]],
        [[0, 0], [0, 0], [0, 0]],
        [[1, 0, 1], [0, 0, 1], [1, 1, 0]],
        [[1, 0, 0], [0, 1, 0], [1, 1, 1]],
    ]
    for mat in fixed:
        a = row_and_maximum_ones(mat)
        print(f"{show(mat)} -> [{a[0]}, {a[1]}]")
    rng = Rng(2643)
    for count, most in [(2000, 6), (3, 100)]:
        total = check = 0
        for _ in range(count):
            m = most if count == 3 else rng.next() % most + 1
            n = most if count == 3 else rng.next() % most + 1
            share = rng.next() % 11
            mat = [[1 if rng.next() % 10 < share else 0 for _ in range(n)] for _ in range(m)]
            a = row_and_maximum_ones(mat)
            total += a[0] + a[1]
            check = (check * 1009 + a[0] * 101 + a[1]) % 1000000007
        print(f"{count} grids of up to {most} by {most}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
