# LeetCode #3012: Minimize Length of Array Using Operations -- the bench
# twin of shrink.kara: 1 when some value is not a multiple of the
# smallest, else the smallest's copies paired off.


def minimum_array_length(nums):
    m = min(nums)
    if any(x % m != 0 for x in nums):
        return 1
    copies = sum(1 for x in nums if x == m)
    return (copies + 1) // 2


seed = 3012


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, rounds = 100, 100000, 5
    cases = []
    for c in range(count):
        base = 1 + next_random() % 1000
        nums = [base * (1 + next_random() % 1000) for _ in range(n)]
        if c % 2 == 1:
            at = next_random() % n
            nums[at] = base * 1000 + 1
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + minimum_array_length(nums) + rnd) % 1000000007
    print(f"{count} arrays of {n} values, {rounds} rounds: checksum {check}")


main()
