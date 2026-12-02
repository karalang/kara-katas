# LeetCode #3022 -- the ★ arm's mirror: bit by bit from the top, a bit
# kept out of the answer when the runs that clear every bit kept out
# need at most k merges.


def min_or_after_operations(nums, k):
    answer = 0
    out = 0
    for bit in range(29, -1, -1):
        trial = out | 1 << bit
        merges = 0
        run = -1
        for x in nums:
            run = run & x & trial
            if run != 0:
                merges += 1
            else:
                run = -1
        if merges > k:
            answer |= 1 << bit
        else:
            out = trial
    return answer


def main():
    first = min_or_after_operations([3, 5, 3, 2, 7], 2)
    second = min_or_after_operations([7, 3, 15, 14, 2, 8], 4)
    third = min_or_after_operations([10, 7, 10, 3, 9, 14, 9, 4], 1)
    print(f"{first} {second} {third}")
    seed = 3022

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = nr()
        lo = nr()
        return hi << 15 | lo

    big = [wide() % (1 << 30) for _ in range(100000)]
    print(f"{min_or_after_operations(big, 50000)} {min_or_after_operations(big, 0)} {min_or_after_operations(big, 99999)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + nr() % 30
        top = [4, 16, 1 << 30][nr() % 3]
        nums = [wide() % top for _ in range(n)]
        k = nr() % n
        least = min_or_after_operations(nums, k)
        total += least
        check = (check * 31 + least) % 1000000007
    print(f"2000 random arrays: OR sum {total}, checksum {check}")


main()
