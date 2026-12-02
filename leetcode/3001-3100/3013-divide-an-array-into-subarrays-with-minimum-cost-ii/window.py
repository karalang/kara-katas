# LeetCode #3013: Divide an Array Into Subarrays With Minimum Cost II --
# mirrors window.kara: every place after the first ranked by (value,
# place), two Fenwick trees over the ranks counting and summing the
# window, and the k - 1 smallest read by descending a power of two at a
# time.


def minimum_cost(nums, k, dist):
    n = len(nums)
    need = k - 1
    order = sorted(range(1, n), key=lambda i: (nums[i], i))
    m = n - 1
    rank = [0] * n
    for r, i in enumerate(order):
        rank[i] = r + 1
    count = [0] * (m + 1)
    total = [0] * (m + 1)
    top = 1
    while top * 2 <= m:
        top *= 2
    best = None
    for r in range(1, n):
        p = rank[r]
        while p <= m:
            count[p] += 1
            total[p] += nums[r]
            p += p & -p
        gone = r - dist - 1
        if gone >= 1:
            p = rank[gone]
            while p <= m:
                count[p] -= 1
                total[p] -= nums[gone]
                p += p & -p
        if r >= need:
            at, left, acc = 0, need, 0
            step = top
            while step > 0:
                if at + step <= m and count[at + step] <= left:
                    at += step
                    left -= count[at]
                    acc += total[at]
                step //= 2
            best = acc if best is None else min(best, acc)
    return nums[0] + best


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    first = minimum_cost([1, 3, 2, 6, 4, 2], 3, 3)
    second = minimum_cost([10, 1, 2, 2, 2, 1], 4, 3)
    third = minimum_cost([10, 8, 18, 9], 3, 1)
    print(f"{first} {second} {third}")
    seed = [3013]
    n = 100000
    big = [1 + (next_random(seed) * 65536 + next_random(seed)) % 1000000000 for _ in range(n)]
    wide = minimum_cost(big, 50000, 80000)
    narrow = minimum_cost(big, 3, 1)
    whole = minimum_cost(big, n, n - 2)
    print(f"{wide} {narrow} {whole}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 3 + next_random(seed) % 58
        top = [3, 10, 1000000000][next_random(seed) % 3]
        nums = [1 + (next_random(seed) * 65536 + next_random(seed)) % top for _ in range(n)]
        k = 3 + next_random(seed) % (n - 2)
        dist = k - 2 + next_random(seed) % (n - k + 1)
        cost = minimum_cost(nums, k, dist)
        total += cost % 1000000007
        check = (check * 31 + cost % 1000000007) % 1000000007
    print(f"2000 random arrays: cost {total}, checksum {check}")


main()
