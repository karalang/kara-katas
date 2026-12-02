# LeetCode #3153 -- mirror of the ★ arm (a_digits.kara): a count of each
# digit seen at each position gives each value's share directly.


def sum_digit_differences(nums):
    seen = []
    total = 0
    for i, x in enumerate(nums):
        v = x
        p = 0
        while v > 0:
            if p == len(seen):
                seen.append([0] * 10)
            d = v % 10
            total += i - seen[p][d]
            seen[p][d] += 1
            v //= 10
            p += 1
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, digits, spread, seed):
    out = []
    for _ in range(n):
        v = 1 + next_random(seed) % min(spread, 9)
        for _ in range(1, digits):
            v = v * 10 + next_random(seed) % spread
        out.append(v)
    return out


def main():
    print(f"{sum_digit_differences([13, 23, 12])} {sum_digit_differences([10, 10, 10, 10])}")
    seed = [3153]
    wide = draw(100000, 9, 10, seed)
    middle = draw(100000, 5, 3, seed)
    narrow = draw(100000, 2, 3, seed)
    print(f"{sum_digit_differences(wide)} {sum_digit_differences(middle)} {sum_digit_differences(narrow)}")
    check = 0
    for _ in range(3000):
        n = 2 + next_random(seed) % 9
        digits = 1 + next_random(seed) % 4
        spread = 1 + next_random(seed) % 10
        check = (check * 31 + sum_digit_differences(draw(n, digits, spread, seed))) % 1000000007
    print(f"3000 random arrays: checksum {check}")


main()
