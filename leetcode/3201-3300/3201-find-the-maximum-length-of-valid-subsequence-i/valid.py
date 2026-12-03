# LeetCode #3201 -- the parities arm in Python, mirrored line for line.


def maximum_length(nums):
    evens = sum(1 for v in nums if v % 2 == 0)
    odds = len(nums) - evens
    alternating = 1
    for i in range(1, len(nums)):
        if nums[i] % 2 != nums[i - 1] % 2:
            alternating += 1
    return max(evens, odds, alternating)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, top, seed):
    return [1 + (next_random(seed) * 32768 + next_random(seed)) % top for _ in range(n)]


def main():
    cases = [[1, 2, 3, 4], [1, 2, 1, 1, 2, 1, 2], [1, 3], [2, 4, 6, 8, 10], [1, 3, 2, 4, 5, 7, 6, 8]]
    print("[" + ", ".join(str(maximum_length(c)) for c in cases) + "]")
    seed = [3201]
    wide = draw(200000, 10000000, seed)
    alternating = list(range(1, 200001))
    mostly_odd = [2 * i + 2 if i % 10 == 0 else 2 * i + 1 for i in range(200000)]
    print(f"[{maximum_length(wide)}, {maximum_length(alternating)}, {maximum_length(mostly_odd)}]")
    total = 0
    check = 0
    for t in range(3000):
        n = 2 + next_random(seed) % 39
        top = 10000000 if t % 2 == 0 else 4
        length = maximum_length(draw(n, top, seed))
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"3000 random arrays: length sum {total}, checksum {check}")


main()
