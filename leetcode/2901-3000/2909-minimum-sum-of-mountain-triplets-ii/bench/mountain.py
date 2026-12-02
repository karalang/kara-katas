# LeetCode #2909: Minimum Sum of Mountain Triplets II -- the bench's
# Python mirror (see mountain.kara).

INF = 2**63 - 1


def minimum_sum(nums):
    n = len(nums)
    after = [INF] * n
    for k in range(n - 2, -1, -1):
        after[k] = min(after[k + 1], nums[k + 1])
    before = nums[0]
    best = INF
    for j in range(1, n - 1):
        if before < nums[j] and after[j] < nums[j]:
            best = min(best, before + nums[j] + after[j])
        before = min(before, nums[j])
    return -1 if best == INF else best


def main():
    seed = 2909

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 100, 5, 100000
    cases = []
    for _ in range(count):
        top = 1 + (next_random() * 32768 + next_random()) % 100000000
        cases.append([1 + (next_random() * 32768 + next_random()) % top for _ in range(n)])
    total = 0
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            best = minimum_sum(nums)
            total += best
            check = (check * 31 + best + 1 + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: sums total {total}, checksum {check}")


main()
