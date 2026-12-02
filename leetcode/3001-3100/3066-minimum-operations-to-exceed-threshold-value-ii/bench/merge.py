# LeetCode #3066 -- the bench twin of merge.kara: heapq, the two smallest
# merged into 2x + y while the smallest is below k.
import heapq


def min_operations(nums, k):
    heap = []
    for v in nums:
        heapq.heappush(heap, v)
    ops = 0
    while heap[0] < k:
        x = heapq.heappop(heap)
        y = heapq.heappop(heap)
        heapq.heappush(heap, 2 * x + y)
        ops += 1
    return ops


seed = 3066


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 2000, 1000, 3
    cases = []
    ks = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            nums.append(1 + (hi * 32768 + nr()) % 1000000)
        hi = nr()
        ks.append(1 + (hi * 32768 + nr()) % 3000000)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for c in range(count):
            ops = min_operations(cases[c], ks[c] + rnd)
            check = (check * 31 + ops + rnd) % 1000000007
    print(f"{count} arrays of {size} values, {rounds} rounds: checksum {check}")


main()
