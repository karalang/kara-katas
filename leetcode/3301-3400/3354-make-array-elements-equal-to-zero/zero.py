# LeetCode #3354 -- the ★ arm in Python: one pass with the sum to the
# left of each place and the total. Starting at a 0, the walk takes one
# from each side by turns, starting with the side it faces, so it clears
# everything when the sides are equal, either way, or when the side it
# faces holds one more.


def count_valid_selections(nums):
    total = sum(nums)
    left = 0
    count = 0
    for x in nums:
        if x == 0:
            difference = left - (total - left)
            if difference == 0:
                count += 2
            elif difference == 1 or difference == -1:
                count += 1
        left += x
    return count


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # LeetCode's two examples and four more: a lone 0, a 1 beside a 0,
    # three 0s, and sides of 4 and 3 around one 0
    examples = [[1, 0, 2, 0, 3], [2, 3, 4, 0, 4, 1, 0], [0], [1, 0], [0, 0, 0], [1, 3, 0, 2, 1]]
    print(f"[{', '.join(str(count_valid_selections(nums)) for nums in examples)}]")
    # 100 values, the constraints' most: all 0, 100s with a 0 just left of
    # the middle and one at the end, and values to 100 at random, about
    # one in three a 0
    seed = [3354]
    zeros = [0] * 100
    middle = [100] * 100
    middle[49] = 0
    middle[99] = 0
    scattered = []
    for _ in range(100):
        scattered.append(0 if next_random(seed) % 3 == 0 else next_random(seed) % 101)
    big = [count_valid_selections(nums) for nums in (zeros, middle, scattered)]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random arrays of 1 to 20 values from 0 to a top of 0 to 5,
    # one place made 0
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 20
        top = next_random(seed) % 6
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        nums[next_random(seed) % n] = 0
        got = count_valid_selections(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
