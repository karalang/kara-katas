# LeetCode #3722: Sum of K Subarrays
# With Length at Least M -- the star
# arm mirrored in Python. Prefix sums
# plus a DP over segment count with a
# running best of prev[s] - prefix[s]
# over eligible segment starts. The
# output is byte-identical to the Kara
# arms.


def sum_of_k_subarrays(nums, k, m):
    n = len(nums)
    neg = -400000000000000
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    prev = [0] * (n + 1)
    for _ in range(k):
        cur = [neg] * (n + 1)
        best = neg
        for i in range(n + 1):
            if i >= m:
                s = i - m
                if prev[s] != neg:
                    cand = prev[s] - prefix[s]
                    if cand > best:
                        best = cand
            if i > 0:
                cur[i] = cur[i - 1]
            if best != neg:
                cand = prefix[i] + best
                if cand > cur[i]:
                    cur[i] = cand
        prev = cur
    return prev[n]


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_nums(length, bound, rng):
    return [rng.next() % (2 * bound + 1)
            - bound for _ in range(length)]


def main():
    cases = [([1, 2, -1, 3, 3, 4], 2, 2), ([-10, 3, -1, -2], 4, 1), ([5], 1, 1), ([-5], 1, 1), ([1, 2, 3], 1, 3), ([1, 2, 3], 3, 1), ([-1, -2, -3], 1, 2), ([-1, -2, -3], 1, 3), ([10, -100, 10], 2, 1), ([10, -100, 10], 1, 1), ([2, -1, 2, -1, 2], 2, 2), ([3, 3, 3, 3], 2, 2), ([0, 0, 0], 2, 1), ([-3, 5, -3, 5, -3], 2, 2), ([4, -2, 4, -2, 4], 1, 3), ([4, -2, 4, -2, 4], 2, 2), ([1, -5, 1, -5, 1], 3, 1), ([2, 2, -10, 2, 2], 2, 2), ([-2, -2, -2, -2], 2, 2), ([7, -1, -1, 7, -1, -1, 7], 3, 2), ([-4, -1, -4, -1], 2, 2), ([5, 5, 5, -100, 5, 5, 5], 2, 3)]
    print(" ".join(
        str(sum_of_k_subarrays(n, k, m))
        for n, k, m in cases))
    rng = Lcg(3722)
    big = 0
    for _ in range(200):
        nums = gen_nums(18, 9, rng)
        m = 1 + rng.next() % 3
        k = 1 + rng.next() % 3
        big = fold(big,
                   sum_of_k_subarrays(
                       nums, k, m))
    print(f"big case: checksum {big}")
    rng = Lcg(3722)
    check = 0
    for _ in range(1000):
        length = 3 + rng.next() % 10
        nums = gen_nums(length, 6, rng)
        m = 1 + rng.next() % 3
        max_k = min(4, length // m)
        k = 1 + rng.next() % max_k
        check = fold(check,
                     sum_of_k_subarrays(
                         nums, k, m))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
