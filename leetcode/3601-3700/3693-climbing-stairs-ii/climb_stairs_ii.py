# LeetCode #3693: Climbing Stairs II --
# the star arm mirrored in Python. There
# are n steps, numbered 1..n, and you start
# on the ground, step 0. From step i you
# may jump 1, 2 or 3 steps to step j; the
# jump costs costs[j - 1] (the landing
# step's entry in the 0-indexed array) plus
# (j - i)^2. Return the minimum total cost
# to reach step n. The output is
# byte-identical to the Kara arms.
#

INF = float("inf")


def climb_stairs_ii(n, costs):
    steps = min(n, len(costs))
    if steps <= 0:
        return 0
    prev1, prev2, prev3 = 0, INF, INF
    for j in range(1, steps + 1):
        cur = costs[j - 1] + min(
            prev1 + 1, prev2 + 4, prev3 + 9)
        prev1, prev2, prev3 = cur, prev1, prev2
    return prev1


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    return [1 + rng.next() % 10000
            for _ in range(200)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [1 + rng.next() % 20
            for _ in range(n)]


def main():
    cases = [
        [1, 2, 3, 4],
        [5, 1, 6, 2],
        [9, 8, 3],
        [],
        [1],
        [10000],
        [1, 1],
        [100, 1],
        [100, 100, 1],
        [1, 100, 100, 1],
        [3, 3, 3, 3, 3, 3],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [10000, 10000, 10000, 10000, 10000,
         10000],
        [10, 9, 8, 7, 6, 5],
        [5, 6, 7, 8, 9, 10],
        [1, 100, 1, 100, 1, 100, 1],
        [2, 2, 2],
        [0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [4, 1, 4, 1, 4, 1, 4],
        [7],
        [7, 7],
        [7, 7, 7],
        [7, 7, 7, 7],
        [1, 10000, 1, 10000, 1],
        [10000, 1, 1, 1, 1, 1],
    ]
    print(" ".join(
        str(climb_stairs_ii(len(c), c))
        for c in cases))
    rng = Lcg(3693)
    big = 0
    for _ in range(200):
        costs = big_case(rng)
        big = fold(big, climb_stairs_ii(
            len(costs), costs))
    print(f"big case: checksum {big}")
    rng = Lcg(3693)
    check = 0
    for _ in range(1000):
        costs = random_case(rng)
        check = fold(check, climb_stairs_ii(
            len(costs), costs))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
