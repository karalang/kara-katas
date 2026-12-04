# LeetCode #3354 -- the bench in Python, the ★ arm: one pass with the sum to the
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


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 1000 arrays of 100 values, the constraints' most, from 0 to 2, drawn
    # once; then 900 rounds, each setting one place in every array to a
    # new value and answering every array again
    seed = [3354]
    arrays = [[next_random(seed) % 3 for _ in range(100)] for _ in range(1000)]
    total = 0
    check = 0
    for r in range(900):
        for j, nums in enumerate(arrays):
            nums[(r * 37 + j) % 100] = (r + j) % 3
            got = count_valid_selections(nums)
            total += got
            check = (check * 31 + got) % 1000000007
    print(f"900 rounds over 1000 arrays of 100 values: sum {total}, checksum {check}")


main()
