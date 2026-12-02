"""LeetCode #2616: Minimize the Maximum Difference of Pairs -- the Python
mirror of the ★ arm: sorted, a limit binary-searched, and the pairs
within it counted greedily over neighbours."""


def pairs_within(s, limit):
    pairs = 0
    i = 1
    while i < len(s):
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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ([10, 1, 2, 7, 1, 3], 2),
        ([4, 2, 1, 2], 1),
        ([5], 0),
        ([1, 100], 1),
        ([1, 2, 3, 4], 2),
        ([1, 3, 4, 6], 2),
    ]
    for nums, p in fixed:
        print(f"{show(nums)}, p = {p} -> {minimize_max(nums, p)}")
    seed = [2616]
    for count, most, top in [(2000, 10, 20), (3, 300, 1000000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            nums = []
            for _ in range(n):
                hi = next_random(seed)
                nums.append((hi * 32768 + next_random(seed)) % top)
            p = next_random(seed) % (n // 2 + 1)
            answer = minimize_max(nums, p)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {most} numbers below {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
