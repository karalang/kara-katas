# LeetCode #2656: Maximum Sum With Exactly K Elements -- the ★ arm in
# Python, benched: the largest number found by one scan, the score in
# closed form, and the same workload as score.kara.

seed = 2656


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def big():
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % 1000000000 + 1


def maximize_sum(nums, k):
    m = nums[0]
    for v in nums:
        if v > m:
            m = v
    return k * m + k * (k - 1) // 2


def main():
    n = 200000
    nums = [big() for _ in range(n)]
    check = 0
    for p in range(2000):
        for _ in range(100):
            a = next_random()
            b = next_random()
            nums[(a * 32768 + b) % n] = big()
        k = next_random() % 1000 + 1
        answer = maximize_sum(nums, k)
        check = (check * 1009 + answer + p) % 1000000007
    print(f"2000 passes over 200000 numbers: checksum {check}")


main()
