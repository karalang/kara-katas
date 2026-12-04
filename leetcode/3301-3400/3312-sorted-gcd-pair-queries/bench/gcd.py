# LeetCode #3312 -- the bench, in Python, the same as gcd.kara: pairs
# counted by their gcd from the top down, m(m - 1)/2 pairs among the m
# multiples of g less those already counted at 2g, 3g, ...; running
# totals over g, and each query answered by a binary search for the
# first total past it.
from bisect import bisect_right


def gcd_values(nums, queries):
    top = max(nums)
    count = [0] * (top + 1)
    for x in nums:
        count[x] += 1
    exact = [0] * (top + 1)
    for g in range(top, 0, -1):
        m = sum(count[k] for k in range(g, top + 1, g))
        above = sum(exact[k] for k in range(2 * g, top + 1, g))
        exact[g] = m * (m - 1) // 2 - above
    upto = [0] * (top + 1)
    for g in range(1, top + 1):
        upto[g] = upto[g - 1] + exact[g]
    return [bisect_right(upto, q) for q in queries]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 30 arrays of 100000 numbers from 1 to 50000, the constraints'
    # most, each with 100000 queries over all its pairs, all drawn before
    # any is answered
    n = 100000
    pairs = n * (n - 1) // 2
    seed = [3312]
    cases = []
    for _ in range(30):
        nums = [1 + next_random(seed) % 50000 for _ in range(n)]
        queries = []
        for _ in range(n):
            a = next_random(seed)
            b = next_random(seed)
            c = next_random(seed)
            queries.append(((a * 32768 + b) * 32768 + c) % pairs)
        cases.append((nums, queries))
    total = 0
    check = 0
    for nums, queries in cases:
        for x in gcd_values(nums, queries):
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"{len(cases)} arrays of {n} numbers: sum {total}, checksum {check}")


main()
