from collections import deque


def constrained_subset_sum(nums, k):
    best = [0] * len(nums)
    window = deque()
    answer = None
    for i in range(len(nums)):
        if window and window[0] == i - k - 1:
            window.popleft()
        before = max(best[window[0]], 0) if window else 0
        best[i] = nums[i] + before
        answer = best[i] if answer is None else max(answer, best[i])
        while window and best[window[-1]] <= best[i]:
            window.pop()
        window.append(i)
    return answer


def main():
    seed = 1425
    pool = []
    for _ in range(1000000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        pool.append(seed // 65536 % 20001 - 10000)
    check = 0
    for _ in range(500):
        seed = (seed * 1103515245 + 12345) % 2147483648
        start = seed // 65536 % 900001
        seed = (seed * 1103515245 + 12345) % 2147483648
        k = 1 + seed // 65536 % 1000
        check = (check * 131 + constrained_subset_sum(pool[start:start + 100000], k)) % 1000000007
    print(f"500 windows of 10^5 numbers: checksum {check}")


main()
