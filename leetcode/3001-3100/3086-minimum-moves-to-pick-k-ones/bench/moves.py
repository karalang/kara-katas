# LeetCode #3086 bench -- the ★ arm's mirror: the longest run up to 3
# from its middle, the rest made at 2 each; or every change used and the
# best window of the other ones by prefix sums to its median.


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
    count, size, rounds = 8, 400000, 3
    seed = 3086

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = [[1 if nr() % 2 == 0 else 0 for _ in range(size)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for i, nums in enumerate(cases):
            k = 1000 * (rnd + 1) + 37 * i
            changes = 10 * i + rnd
            check = (check * 31 + minimum_moves(nums, k, changes) % 1000000007) % 1000000007
    print(f"{count} arrays of {size} places, {rounds} rounds: checksum {check}")


main()
