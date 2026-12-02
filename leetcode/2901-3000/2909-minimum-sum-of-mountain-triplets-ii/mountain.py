# LeetCode #2909: Minimum Sum of Mountain Triplets II -- the Python mirror
# of the ★ arm (mountain.kara): the smallest after each index from the
# back, then one sweep forward with the smallest so far.


def minimum_sum(nums):
    n = len(nums)
    after = [float("inf")] * n
    for k in range(n - 2, -1, -1):
        after[k] = min(after[k + 1], nums[k + 1])
    before = nums[0]
    best = None
    for j in range(1, n - 1):
        if before < nums[j] and after[j] < nums[j]:
            s = before + nums[j] + after[j]
            best = s if best is None else min(best, s)
        before = min(before, nums[j])
    return -1 if best is None else best


seed = 2909


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{minimum_sum([8, 6, 1, 5, 3])} {minimum_sum([5, 4, 8, 7, 10, 2])} {minimum_sum([6, 5, 4, 3, 4, 5])}")
    peak = [100000000 - abs(i - 50000) * 1000 for i in range(100000)]
    valley = [1 + abs(i - 50000) * 1000 for i in range(100000)]
    print(f"{minimum_sum(peak)} {minimum_sum(valley)}")
    none = total = check = 0
    for c in range(3005):
        n = 3 + next_random() % 998 if c < 3000 else 100000
        top = 1 + (next_random() * 32768 + next_random()) % 100000000
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        best = minimum_sum(nums)
        if best < 0:
            none += 1
        else:
            total += best
        check = (check * 31 + best + 1) % 1000000007
    print(f"3005 random cases: {none} with no mountain, sums total {total}, checksum {check}")


main()
