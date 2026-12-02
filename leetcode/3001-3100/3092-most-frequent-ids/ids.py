# LeetCode #3092 -- the ★ arm's mirror: counts in a dict, every new
# (count, id) pushed on a heap (negated, heapq being smallest first),
# stale tops popped before the answer is read.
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

    def digest(ans):
        h = 0
        for a in ans:
            h = (h * 31 + a) % 1000000007
        return h

    def show(v):
        return "[" + ", ".join(str(x) for x in v) + "]"

    print(f"{show(most_frequent_i_ds([2, 3, 2, 1], [3, 2, -3, 1]))} {show(most_frequent_i_ds([5, 5, 3], [2, -2, 1]))}")
    nums, freq = steps(20000, 1000, 100000)
    wide = most_frequent_i_ds(nums, freq)
    nums, freq = steps(100000, 10, 1000)
    narrow = most_frequent_i_ds(nums, freq)
    print(f"{wide[19999]} {digest(wide)} {narrow[99999]} {digest(narrow)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + nr() % 50
        ids = 1 + nr() % 8
        nums, freq = steps(n, ids, 20)
        ans = most_frequent_i_ds(nums, freq)
        total += ans[-1]
        check = (check * 31 + digest(ans)) % 1000000007
    print(f"2000 random runs: last answers sum {total}, checksum {check}")


main()
