"""LeetCode #2616: Minimize the Maximum Difference of Pairs -- the ★ arm in
Python, benched: sorted, the limit binary-searched, the pairs within it
counted greedily over neighbours, and the same workload as pairs.kara."""


def pairs_within(s, limit):
    pairs = 0
    i = 1
    n = len(s)
    while i < n:
        if s[i] - s[i - 1] <= limit:
            pairs += 1
            i += 2
        else:
            i += 1
    return pairs


def minimize_max(nums, p):
    s = sorted(nums)
    lo, hi = 0, s[-1] - s[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if pairs_within(s, mid) >= p:
            hi = mid
        else:
            lo = mid + 1
    return lo


def main():
    seed = 2616

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    n = 20000
    nums = [wide() % 1000000000 for _ in range(n)]
    check = 0
    for pass_ in range(600):
        for _ in range(100):
            at = wide() % n
            nums[at] = wide() % 1000000000
        p = wide() % (n // 2 + 1)
        check = (check * 31 + minimize_max(nums, p) % 1000000007 + pass_) % 1000000007
    print(f"600 passes over 20000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
