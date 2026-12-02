# LeetCode #1984 bench: ten arrays of 1000 scores from 0 to 10^5 drawn
# once; then 20000 calls of the ★ arm, each on the array and with the k
# the checksum so far picks.


def minimum_difference(nums, k):
    # the scores sorted; the k closest scores are then some run of k in a
    # row, and the run's spread is its last less its first, so the least
    # over every start
    s = sorted(nums)
    best = 1 << 63
    for i in range(len(s) - k + 1):
        best = min(best, s[i + k - 1] - s[i])
    return best


seed = 1984


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


sets = []
for _ in range(10):
    nums = []
    for _ in range(1000):
        a = next_random()
        b = next_random()
        nums.append((a * 32768 + b) % 100001)
    sets.append(nums)
check = 0
for _ in range(20000):
    k = 1 + check % 1000
    check = (check * 31 + minimum_difference(sets[check % 10], k) + 1) % 1000000007
print(f"20000 calls: checksum {check}")
