# LeetCode #3684: Maximize Sum of At Most K
# Distinct Elements -- the star arm mirrored in
# Python. Choose at most k distinct elements of
# the positive array nums maximizing their sum
# and return them in strictly descending order;
# positivity makes that the k largest distinct
# values. The output is byte-identical to the
# Kara arms.
#

def max_k_distinct(nums, k):
    vals = sorted(nums)
    deduped = []
    for x in vals:
        if not deduped or deduped[-1] != x:
            deduped.append(x)
    deduped.reverse()
    return deduped[:max(k, 0)]


def fold(check, x):
    return (check * 131 + x) % 1000000007


def fold_all(check, out):
    for x in out:
        check = fold(check, x)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 100
    k = 1 + (7 * t) % n
    nums = [1 + (37 * t + 53 * i) % 50
            for i in range(n)]
    return nums, k


def random_case(rng):
    n = 1 + rng.next() % 20
    nums = [1 + rng.next() % 10
            for _ in range(n)]
    k = 1 + rng.next() % n
    return nums, k


def format_case(out):
    if not out:
        return "[]"
    return " ".join(str(x) for x in out)


def main():
    cases = [
        [84, 93, 100, 77, 90],
        [84, 93, 100, 77, 93],
        [1, 1, 1, 2, 2, 2],
        [],
        [7],
        [5, 5, 5],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [10, 10, 9, 9, 8],
        [1000000000, 1, 1000000000],
        [3, 1, 3, 1, 3],
        [9, 8, 7, 6],
        [4, 4, 4, 4],
        [6, 1, 6, 2, 6, 3],
        [50, 49, 48, 47],
        [1, 100, 2, 99, 3, 98],
        [8, 8, 7, 7, 6, 6, 5],
        [2, 2, 1],
    ]
    ks = [3, 3, 6, 1, 1, 2, 5, 2, 3,
          2, 1, 0, 4, 6, 3, 3, 4, 3]
    print(" | ".join(
        format_case(max_k_distinct(nums, k))
        for nums, k in zip(cases, ks)))
    big = 0
    for t in range(200):
        nums, k = big_case(t)
        big = fold_all(
            big, max_k_distinct(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3684)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold_all(
            check, max_k_distinct(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
