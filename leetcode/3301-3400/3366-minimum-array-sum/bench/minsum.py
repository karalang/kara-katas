# LeetCode #3366 -- the bench in Python, the ★ arm: a table of the least sum so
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


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 values up to 10^5, the constraints' most, drawn once; then 50
    # rounds, the r-th with k = 1000 + 2000 r, op1 = 100 - r % 30 and
    # op2 = 70 + r % 30
    seed = [3366]
    n = 100
    nums = [(next_random(seed) * 32768 + next_random(seed)) % 100001 for _ in range(n)]
    total = 0
    check = 0
    for r in range(50):
        got = min_array_sum(nums, 1000 + 2000 * r, 100 - r % 30, 70 + r % 30)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"50 rounds over 100 values: sum {total}, checksum {check}")


main()
