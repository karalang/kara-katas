# LeetCode #3020 -- the ★ arm's mirror: counts, and from each value above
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
    first = maximum_length([5, 4, 1, 2, 2])
    second = maximum_length([1, 3, 2, 4])
    print(f"{first} {second}")
    ones = [1] * 100000
    chain = [2, 2, 4, 4, 16, 16, 256, 256, 65536]
    chain += [1000000000] * (100000 - len(chain))
    print(f"{maximum_length(ones)} {maximum_length(chain)}")
    pool = [1, 2, 3, 4, 5, 9, 16, 25, 81, 256, 625, 6561, 65536, 390625, 43046721]
    seed = 3020

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + nr() % 29
        span = [4, 8, 15][nr() % 3]
        nums = [pool[nr() % span] for _ in range(n)]
        size = maximum_length(nums)
        total += size
        check = (check * 31 + size) % 1000000007
    print(f"20000 random arrays: {total} elements, checksum {check}")


main()
