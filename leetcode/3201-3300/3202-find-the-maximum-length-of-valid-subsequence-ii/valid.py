# LeetCode #3202 -- the table arm in Python, mirrored line for line.


def maximum_length(nums, k):
    best = [[0] * k for _ in range(k)]
    longest = 0
    for v in nums:
        x = v % k
        for y in range(k):
            best[y][x] = best[x][y] + 1
            longest = max(longest, best[y][x])
    return longest


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, top, seed):
    return [1 + (next_random(seed) * 32768 + next_random(seed)) % top for _ in range(n)]


def main():
    cases = [([1, 2, 3, 4, 5], 2), ([1, 4, 2, 3, 1, 4], 3), ([1, 2], 1), ([5, 5, 5], 7)]
    print("[" + ", ".join(str(maximum_length(nums, k)) for nums, k in cases) + "]")
    seed = [3202]
    wide = draw(1000, 10000000, seed)
    small = draw(1000, 30, seed)
    counting = list(range(1, 1001))
    print(f"[{maximum_length(wide, 1000)}, {maximum_length(small, 7)}, {maximum_length(counting, 1000)}]")
    total = 0
    check = 0
    for t in range(1000):
        n = 2 + next_random(seed) % 39
        if t % 2 == 0:
            top, k = 10000000, 1 + next_random(seed) % 1000
        else:
            top, k = 20, 1 + next_random(seed) % 10
        length = maximum_length(draw(n, top, seed), k)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"1000 random arrays: length sum {total}, checksum {check}")


main()
