# LeetCode #2656: Maximum Sum With Exactly K Elements -- Python mirror of
# the ★ arm. The largest number m is always the one to take, and taking
# it leaves m + 1, the largest again, so the score is m + (m + 1) + ... +
# (m + k - 1) = k m + k (k - 1) / 2.


def maximize_sum(nums, k):
    m = max(nums)
    return k * m + k * (k - 1) // 2


seed = 2656


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [([1, 2, 3, 4, 5], 3), ([5, 5, 5], 2), ([1], 1), ([3, 1], 1),
             ([7, 7, 7, 7], 4), ([1, 100], 100)]
    for nums, k in fixed:
        print(f"{show(nums)} k {k} -> {maximize_sum(nums, k)}")
    for count, most in [(2000, 10), (3, 100)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            nums = [next_random() % 100 + 1 for _ in range(n)]
            k = next_random() % 100 + 1
            answer = maximize_sum(nums, k)
            total += answer
            check = (check * 1009 + answer) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
