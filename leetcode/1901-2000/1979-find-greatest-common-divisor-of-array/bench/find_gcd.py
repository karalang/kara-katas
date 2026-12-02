# LeetCode #1979 bench: ten lists of 1000 values up to 1000, each the
# multiples of its own factor, drawn once; then 250000 calls of the ★ arm,
# each on the list the checksum so far picks.


def find_gcd(nums):
    # the smallest and the largest in one walk, then Euclid's algorithm,
    # the larger replaced by the remainder until it is zero
    small = large = nums[0]
    for x in nums:
        small = min(small, x)
        large = max(large, x)
    a, b = large, small
    while b != 0:
        a, b = b, a % b
    return a


seed = 1979


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(10):
    factor = 1 + next_random() % 30
    lists.append([factor * (1 + next_random() % (1000 // factor)) for _ in range(1000)])
check = 0
for _ in range(250000):
    check = (check * 31 + find_gcd(lists[check % 10])) % 1000000007
print(f"250000 calls: checksum {check}")
