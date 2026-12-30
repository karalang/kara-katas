# LeetCode #3683: Earliest Time to Finish One
# Task -- the star arm mirrored in Python. min(s
# + t for s, t in tasks) is the same iterator
# minimum as the Kara arm's
# iter().map(...).min().unwrap(), with the non-
# empty guarantee coming from the constraints in
# both. The output is byte-identical to the Kara
# arms.
#



MOD = 1000000007


def earliest_time(tasks):
    return min(s + t for s, t in tasks)


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 100
    return [[1 + (37 * i + 11 * t) % 100,
             1 + (53 * i + 7 * t) % 100]
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [[1 + rng.next() % 20,
             1 + rng.next() % 20]
            for _ in range(n)]


def main():
    cases = [
        [[1, 6], [2, 3]],
        [[100, 100], [100, 100], [100, 100]],
        [[1, 1]],
        [[100, 100]],
        [[1, 100], [100, 1]],
        [[50, 50], [1, 99], [99, 1]],
        [[2, 3], [5, 1], [1, 8], [4, 2]],
        [[10, 1], [1, 10], [5, 5]],
        [[3, 3], [3, 3], [3, 3]],
        [[100, 1], [1, 1]],
        [[1, 1], [100, 100]],
        [[99, 100], [100, 99], [98, 100]],
        [[1, 2], [2, 2], [3, 1]],
        [[7, 8], [8, 7], [1, 20]],
        [[40, 60], [60, 40], [30, 30]],
        [[5, 5], [4, 4], [6, 3]],
        [[90, 10], [10, 90], [50, 49]],
        [[1, 99], [2, 98], [3, 97]],
        [[20, 20], [19, 20], [20, 19]],
        [[6, 1], [1, 6], [2, 2]],
    ]
    print(" ".join(
        str(earliest_time(tasks))
        for tasks in cases))
    big = 0
    for t in range(200):
        big = fold(big,
                   earliest_time(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3683)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     earliest_time(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
