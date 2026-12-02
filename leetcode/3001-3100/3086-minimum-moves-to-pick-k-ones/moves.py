# LeetCode #3086 -- the ★ arm's mirror: the longest run up to 3 from its
# middle, the rest made at 2 each; or every change used and the best
# window of the other ones by prefix sums to its median.


def minimum_moves(nums, k, max_changes):
    run = 0
    longest = 0
    ones = []
    for i, x in enumerate(nums):
        if x == 1:
            run += 1
            ones.append(i)
        else:
            run = 0
        longest = max(longest, run)
    near = min(longest, 3, k)
    if near + max_changes >= k:
        return max(near - 1, 0) + 2 * (k - near)
    need = k - max_changes
    prefix = [0] * (len(ones) + 1)
    for i in range(len(ones)):
        prefix[i + 1] = prefix[i] + ones[i]
    best = None
    for l in range(len(ones) - need + 1):
        r = l + need
        m = l + need // 2
        left = ones[m] * (m - l) - (prefix[m] - prefix[l])
        right = (prefix[r] - prefix[m + 1]) - ones[m] * (r - m - 1)
        if best is None or left + right < best:
            best = left + right
    return best + 2 * max_changes


def main():
    first = minimum_moves([1, 1, 0, 0, 0, 1, 1, 0, 0, 1], 3, 1)
    second = minimum_moves([0, 0, 0, 0], 2, 3)
    print(f"{first} {second}")
    every_other = [1 if i % 2 == 0 else 0 for i in range(100000)]
    print(f"{minimum_moves(every_other, 40, 10)} {minimum_moves(every_other, 1000, 100000)}")
    seed = 3086

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + nr() % 39
        chance = 1 + nr() % 3
        nums = [1 if nr() % 4 < chance else 0 for _ in range(n)]
        changes = nr() % 6
        ones = sum(nums)
        if ones + changes == 0:
            continue
        k = 1 + nr() % (ones + changes)
        moves = minimum_moves(nums, k, changes)
        total += moves
        check = (check * 31 + moves) % 1000000007
    print(f"20000 random arrays: moves sum {total}, checksum {check}")


main()
