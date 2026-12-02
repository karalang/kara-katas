# LeetCode #3153 -- the ★ arm in Python: a count of each digit seen at
# each position gives each value's share directly.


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


def main():
    seed = [3153]
    cases = []
    for c in range(6):
        nums = []
        for _ in range(100000):
            v = 1 + next_random(seed) % 9
            for _ in range(1, 9 - c):
                v = v * 10 + next_random(seed) % 10
            nums.append(v)
        cases.append(nums)
    check = 0
    for _ in range(5):
        for nums in cases:
            check = (check * 31 + sum_digit_differences(nums)) % 1000000007
    print(f"6 arrays of 100000 values, 5 rounds: checksum {check}")


main()
