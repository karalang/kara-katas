# LeetCode #3020: Find the Maximum Number of Elements in Subset -- the
# bench twin of subset.kara: counts in a dict, and from each value above
# 1 the chain squared while two copies are there; the 1s any odd number.


def maximum_length(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    ones = counts.get(1, 0)
    best = max(ones if ones % 2 == 1 else ones - 1, 1)
    for x in counts:
        if x == 1:
            continue
        size = 0
        v = x
        while True:
            c = counts.get(v, 0)
            if c == 0:
                size -= 1
                break
            if c == 1 or v > 1000000000 // v:
                size += 1
                break
            size += 2
            v = v * v
        best = max(best, size)
    return best


def main():
    count, n, rounds = 50, 100000, 3
    seed = 3020
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            base = 1 + (seed // 65536) % 2000
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(base * base if (seed // 65536) % 4 == 0 else base)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + maximum_length(nums) + rnd) % 1000000007
    print(f"{count} arrays of {n} values, {rounds} rounds: checksum {check}")


main()
