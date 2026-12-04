# LeetCode #3392 -- mirrors three.kara: every run of three values, kept
# when twice the sum of the first and third equals the middle one.


def count_subarrays(nums):
    return sum(1 for i in range(len(nums) - 2) if 2 * (nums[i] + nums[i + 2]) == nums[i + 1])


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [[1, 2, 1, 4, 1], [1, 1, 1], [0, 0, 0], [1, 3, 0, 1, 1], [-2, -8, -2, -6, 5], [4, 1, -2, 6, 1]]
    print(show([count_subarrays(v) for v in examples]))
    seed = [3392]
    zeros = [0] * 100
    alternating = [1 if i % 2 == 0 else 4 for i in range(100)]
    random = [next_random(seed) % 5 - 2 for _ in range(100)]
    print(show([count_subarrays(zeros), count_subarrays(alternating), count_subarrays(random)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 3 + next_random(seed) % 10
        top = next_random(seed) % 5
        nums = [next_random(seed) % (2 * top + 1) - top for _ in range(n)]
        got = count_subarrays(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
