# LeetCode #1862: Sum of Floored Pairs -- the ★ arm in Python


def sum_of_floored_pairs(nums):
    top = max(nums)
    count = [0] * (top + 1)
    for x in nums:
        count[x] += 1
    below = [0] * (top + 2)
    for v in range(top + 1):
        below[v + 1] = below[v] + count[v]
    total = 0
    for d in range(1, top + 1):
        if count[d] == 0:
            continue
        k = 1
        while k * d <= top:
            hi = min(k * d + d, top + 1)
            total = (total + count[d] * k % 1000000007 * (below[hi] - below[k * d])) % 1000000007
            k += 1
    return total


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def main():
    global seed
    print(f"{sum_of_floored_pairs([2, 5, 9])} {sum_of_floored_pairs([7, 7, 7, 7, 7, 7, 7])}")
    print(f"{sum_of_floored_pairs([1])} {sum_of_floored_pairs([1, 100000])} {sum_of_floored_pairs(list(range(1, 11)))} {sum_of_floored_pairs([1, 1, 1, 99999])}")
    ones = [1] * 100000
    seed = 1862
    wide = [1 + wide_random() % 100000 for _ in range(100000)]
    rising = list(range(1, 100001))
    print(f"the most: {sum_of_floored_pairs(ones)} {sum_of_floored_pairs(wide)} {sum_of_floored_pairs(rising)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 10
        nums = [1 + next_random() % 30 for _ in range(n)]
        check = (check * 31 + sum_of_floored_pairs(nums)) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
