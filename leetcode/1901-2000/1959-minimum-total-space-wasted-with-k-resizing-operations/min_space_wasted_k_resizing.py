# LeetCode #1959: Minimum Total Space Wasted With K Resizing Operations -- the ★ arm in Python


def min_space_wasted_k_resizing(nums, k):
    n = len(nums)
    INF = float("inf")
    best = [[INF] * (n + 1) for _ in range(k + 2)]
    best[0][0] = 0
    for j in range(1, k + 2):
        for i in range(1, n + 1):
            largest = 0
            s = 0
            l = i
            while l > 0:
                l -= 1
                largest = max(largest, nums[l])
                s += nums[l]
                if best[j - 1][l] != INF:
                    best[j][i] = min(best[j][i], best[j - 1][l] + largest * (i - l) - s)
    return min(best[j][n] for j in range(1, k + 2))


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    m = min_space_wasted_k_resizing
    print(m([10, 20], 0), m([10, 20, 30], 1), m([10, 20, 15, 30, 20], 2))
    print(m([7], 0), m([5, 5, 5, 5], 0), m([3, 1, 4, 1, 5], 4), m([1, 2, 3, 4, 5], 0), m([9, 8, 7, 1], 1))
    seed = 1959
    rnd = []
    for _ in range(200):
        a = next_random()
        b = next_random()
        rnd.append(1 + (a * 32768 + b) % 1000000)
    rising = [5000 * (i + 1) for i in range(200)]
    most = [str(m(rnd, k)) for k in (0, 1, 10, 100, 199)]
    most += [str(m(rising, 0)), str(m(rising, 50))]
    print("the most: " + " ".join(most))
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        nums = [1 + next_random() % 20 for _ in range(n)]
        k = next_random() % n
        check = (check * 31 + m(nums, k)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
