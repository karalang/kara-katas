# LeetCode #3097 -- the ★ arm's mirror: the ORs of every subarray ending
# at j kept in place, the walk left stopping at the first that already
# holds the new value's bits.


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


def bits(count, chance):
    return sum(1 << b for b in range(count) if next_random() % chance == 0)


def main():
    print(f"{minimum_subarray_length([1, 2, 3], 2)} {minimum_subarray_length([2, 1, 8], 10)} {minimum_subarray_length([1, 2], 0)}")
    sparse = [bits(30, 32) for _ in range(200000)]
    print(f"{minimum_subarray_length(sparse, (1 << 30) - 1)} {minimum_subarray_length(sparse, (1 << 29) + (1 << 28))}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 50
        nums = [bits(15, 8) for _ in range(n)]
        k = next_random() % 32768
        length = minimum_subarray_length(nums, k)
        total += length
        check = (check * 31 + length + 1) % 1000000007
    print(f"20000 random arrays: length sum {total}, checksum {check}")


main()
