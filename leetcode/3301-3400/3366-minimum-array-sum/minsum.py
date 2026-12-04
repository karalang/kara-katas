# LeetCode #3366 -- the ★ arm in Python: a table of the least sum so
# far for each count of halvings and of subtractions spent, each value
# taking one of five ways: left alone, halved, less k, halved then less
# k, or less k then halved, the last three only where the subtraction
# finds the value at least k.


def min_array_sum(nums, k, op1, op2):
    big = 1 << 60
    best = [[big] * (op2 + 1) for _ in range(op1 + 1)]
    best[0][0] = 0
    for x in nums:
        half = (x + 1) // 2
        nxt = [[big] * (op2 + 1) for _ in range(op1 + 1)]
        for a in range(op1 + 1):
            for b in range(op2 + 1):
                here = best[a][b]
                if here == big:
                    continue
                nxt[a][b] = min(nxt[a][b], here + x)
                if a < op1:
                    nxt[a + 1][b] = min(nxt[a + 1][b], here + half)
                if b < op2 and x >= k:
                    nxt[a][b + 1] = min(nxt[a][b + 1], here + x - k)
                if a < op1 and b < op2:
                    both = big
                    if half >= k:
                        both = half - k
                    if x >= k:
                        both = min(both, (x - k + 1) // 2)
                    if both < big:
                        nxt[a + 1][b + 1] = min(nxt[a + 1][b + 1], here + both)
        best = nxt
    return min(min(row) for row in best)


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # LeetCode's two examples and three more: no operations, k of 0, and
    # a value that must be halved before it is less k
    examples = [
        ([2, 8, 3, 19, 3], 3, 1, 1),
        ([2, 4, 3], 3, 2, 1),
        ([5, 6], 2, 0, 0),
        ([7, 9], 0, 1, 2),
        ([10, 1], 5, 1, 1),
    ]
    print(f"[{', '.join(str(min_array_sum(*e)) for e in examples)}]")
    # 100 values up to 10^5, the constraints' most: every operation
    # allowed with k of 5 * 10^4; half of them each with k of 1000; and
    # every value 10^5 with k of 10^5
    seed = [3366]
    n = 100
    nums = [(next_random(seed) * 32768 + next_random(seed)) % 100001 for _ in range(n)]
    big = [
        min_array_sum(nums, 50000, n, n),
        min_array_sum(nums, 1000, 50, 50),
        min_array_sum([100000] * n, 100000, n, n),
    ]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random arrays of 1 to 12 values up to a top of 0 to 40, k up
    # to 40, op1 and op2 each up to the length
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 12
        top = next_random(seed) % 41
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        k = next_random(seed) % 41
        op1 = next_random(seed) % (n + 1)
        op2 = next_random(seed) % (n + 1)
        got = min_array_sum(nums, k, op1, op2)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
