# LeetCode #3092 bench -- the ★ arm's mirror: counts in a dict, every
# new (count, id) on a heap (negated, heapq being smallest first), stale
# tops popped.
import heapq


def most_frequent_i_ds(nums, freq):
    counts = {}
    heap = []
    ans = []
    for i in range(len(nums)):
        ident = nums[i]
        count = counts.get(ident, 0) + freq[i]
        counts[ident] = count
        heapq.heappush(heap, (-count, -ident))
        while heap and counts[-heap[0][1]] != -heap[0][0]:
            heapq.heappop(heap)
        ans.append(-heap[0][0] if heap else 0)
    return ans


def main():
    runs, n, ids = 10, 200000, 50000
    seed = 3092

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def steps(n, ids, most):
        held = [0] * (ids + 1)
        nums = []
        freq = []
        for _ in range(n):
            ident = 1 + nr() % ids
            if held[ident] > 0 and nr() % 2 == 0:
                f = -(1 + nr() % held[ident])
            else:
                f = 1 + nr() % most
            held[ident] += f
            nums.append(ident)
            freq.append(f)
        return nums, freq

    cases = [steps(n, ids, 100000) for _ in range(runs)]
    check = 0
    for nums, freq in cases:
        for a in most_frequent_i_ds(nums, freq):
            check = (check * 31 + a) % 1000000007
    print(f"{runs} runs of {n} steps over {ids} ids: checksum {check}")


main()
