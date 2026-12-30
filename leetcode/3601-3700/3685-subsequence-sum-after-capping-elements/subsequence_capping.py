# LeetCode #3685: Subsequence Sum After
# Capping Elements -- the star arm mirrored in
# Python. For each cap x = 1..n every element
# is replaced by min(nums[i], x) and the answer
# says whether some subsequence of the capped
# array sums to exactly k. Sorting and sweeping
# the cap upward, elements below x feed an
# incremental subset-sum table and the capped
# elements contribute t copies of x. The output
# is byte-identical to the Kara arms.
#

def subsequence_capping(nums, k):
    n = len(nums)
    if k < 0:
        return [False] * n
    vals = sorted(nums)
    dp = [False] * (k + 1)
    dp[0] = True
    out = []
    p = 0
    for x in range(1, n + 1):
        while p < n and vals[p] < x:
            v = vals[p]
            if 1 <= v <= k:
                for s in range(k, v - 1, -1):
                    if dp[s - v]:
                        dp[s] = True
            p += 1
        capped = n - p
        ans = False
        t = 0
        while t <= capped and t * x <= k:
            if dp[k - t * x]:
                ans = True
            t += 1
        out.append(ans)
    return out


def fold(check, x):
    return (check * 131 + x) % 1000000007


def fold_all(check, out):
    for b in out:
        check = fold(check, 1 if b else 0)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 14
    k = 1 + (29 * t) % 25
    nums = [1 + (37 * t + 53 * i) % n
            for i in range(n)]
    return nums, k


def random_case(rng):
    n = 1 + rng.next() % 12
    nums = [1 + rng.next() % n
            for _ in range(n)]
    k = 1 + rng.next() % 20
    return nums, k


def format_case(out):
    if not out:
        return "[]"
    return " ".join(str(b).lower()
                    for b in out)


def main():
    cases = [
        [4, 3, 2, 4],
        [1, 2, 3, 4, 5],
        [],
        [1],
        [2],
        [5, 5, 5],
        [5, 5, 5],
        [1, 1, 1, 1],
        [4, 4, 4, 4],
        [3, 1, 4, 1],
        [2, 2, 2],
        [6, 6, 6, 6, 6, 6],
        [1, 2, 3],
        [1, 2, 3],
        [10, 10],
        [3, 3, 3],
        [2, 3, 7, 8],
        [1],
    ]
    ks = [5, 3, 1, 1, 1, 3, 4, 3, 6,
          4, 5, 12, 6, 7, 2, 2, 10, 2]
    print(" | ".join(
        format_case(
            subsequence_capping(nums, k))
        for nums, k in zip(cases, ks)))
    big = 0
    for t in range(200):
        nums, k = big_case(t)
        big = fold_all(
            big, subsequence_capping(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3685)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold_all(
            check, subsequence_capping(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
