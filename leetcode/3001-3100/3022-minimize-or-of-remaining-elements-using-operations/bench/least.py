# LeetCode #3022: Minimize OR of Remaining Elements Using Operations --
# the bench twin of least.kara: bit by bit from the top, a bit kept out
# of the answer when the runs that clear every bit kept out need at most
# k merges.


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
    count, n, rounds = 20, 100000, 5
    seed = 3022
    cases = []

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    for _ in range(count):
        nums = []
        for _ in range(n):
            hi = nr()
            lo = nr()
            nums.append((hi << 15 | lo) % (1 << 30))
        k = nr() % n
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + min_or_after_operations(nums, k) + rnd) % 1000000007
    print(f"{count} arrays of {n} values, {rounds} rounds: checksum {check}")


main()
