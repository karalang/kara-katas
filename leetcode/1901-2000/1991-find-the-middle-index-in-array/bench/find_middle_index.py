# LeetCode #1991 bench: ten arrays of 100 values from -1000 to 1000
# drawn once, each with a middle made at a random place; then 1000000 calls
# of the ★ arm, each on an array the checksum so far picks with one value
# punched to one the checksum picks.


def find_middle_index(nums):
    # the sum to the left of each place kept as the walk goes, and the sum
    # to its right the total less that and the place's own value; the
    # first place where the two agree
    total = sum(nums)
    left = 0
    for i, v in enumerate(nums):
        if left == total - left - v:
            return i
        left += v
    return -1


seed = 1991


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


sets = []
for _ in range(10):
    nums = [next_random() % 2001 - 1000 for _ in range(100)]
    # a middle at place m: the last value set so that the right side's
    # sum matches the left's, when that stays within 1000
    m = next_random() % 99
    last = sum(nums[:m]) - sum(nums[m + 1:99])
    if -1000 <= last <= 1000:
        nums[99] = last
    sets.append(nums)
check = 0
for _ in range(1000000):
    k = check % 10
    place = check % 100
    old = sets[k][place]
    sets[k][place] = check % 2001 - 1000
    check = (check * 31 + find_middle_index(sets[k]) + 2) % 1000000007
    sets[k][place] = old
print(f"1000000 calls: checksum {check}")
