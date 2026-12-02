# LeetCode #3097 bench -- the ★ arm's mirror: the ORs of every subarray
# ending at j kept in place, the walk left stopping at the first that
# already holds the new value's bits.


def minimum_subarray_length(nums, k):
    ors = list(nums)
    best = -1
    for j in range(len(ors)):
        x = ors[j]
        if x >= k:
            return 1
        i = j
        while i > 0:
            i -= 1
            if ors[i] | x == ors[i]:
                break
            ors[i] |= x
            if ors[i] >= k and (best < 0 or j - i + 1 < best):
                best = j - i + 1
    return best


seed = 3097


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size = 8, 200000
    cases = []
    for _ in range(count):
        # one of 30 bits in each value, and a second with chance 1/4
        nums = []
        for _ in range(size):
            v = 1 << (next_random() % 30)
            if next_random() % 4 == 0:
                v |= 1 << (next_random() % 30)
            nums.append(v)
        cases.append(nums)
    check = 0
    for i, nums in enumerate(cases):
        k = (1 << 30) - 1 - 1000 * i
        check = (check * 31 + minimum_subarray_length(nums, k) + 1) % 1000000007
    print(f"{count} arrays of {size} values: checksum {check}")


main()
