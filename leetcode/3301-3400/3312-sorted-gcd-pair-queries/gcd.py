# LeetCode #3312 -- Python mirror of gcd.kara: pairs counted by their
# gcd from the top down, m(m - 1)/2 pairs among the m multiples of g
# less those already counted at 2g, 3g, ...; running totals over g, and
# each query answered by a binary search for the first total past it.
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


def fold(check, answer):
    for x in answer:
        check = (check * 31 + x) % 1000000007
    return (check * 31 + len(answer)) % 1000000007


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        ([2, 3, 4], [0, 2, 2]),
        ([4, 4, 2, 1], [5, 3, 1, 0]),
        ([2, 2], [0, 0]),
        ([1, 2, 3, 4, 5, 6], list(range(15))),
    ]
    for nums, queries in examples:
        print(show(gcd_values(nums, queries)))
    n = 100000
    pairs = n * (n - 1) // 2
    seed = [3312]
    same = [50000] * n
    spread = [1 + next_random(seed) % 50000 for _ in range(n)]
    sixes = [6 * (1 + next_random(seed) % 8333) for _ in range(n)]
    lines = []
    for nums in [same, spread, sixes]:
        queries = []
        for _ in range(n):
            a = next_random(seed)
            b = next_random(seed)
            c = next_random(seed)
            queries.append(((a * 32768 + b) * 32768 + c) % pairs)
        answer = gcd_values(nums, queries)
        lines.append(f"sum {sum(answer)} checksum {fold(0, answer)}")
    print("; ".join(lines))
    check = 0
    total = 0
    for _ in range(2000):
        length = 2 + next_random(seed) % 11
        nums = [1 + next_random(seed) % 60 for _ in range(length)]
        queries = list(range(length * (length - 1) // 2))
        for i in range(len(queries) - 1, 0, -1):
            j = next_random(seed) % (i + 1)
            queries[i], queries[j] = queries[j], queries[i]
        answer = gcd_values(nums, queries)
        total += sum(answer)
        check = fold(check, answer)
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
