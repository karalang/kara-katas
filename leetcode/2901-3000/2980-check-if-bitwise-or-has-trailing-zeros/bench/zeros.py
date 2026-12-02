# LeetCode #2980: Check if Bitwise OR Has Trailing Zeros -- the bench
# mirror of zeros.kara: two or more even numbers, counted until the
# second.


def has_trailing_zeros(nums):
    even = 0
    for x in nums:
        if x % 2 == 0:
            even += 1
            if even == 2:
                return True
    return False


SEED = [2980]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 100000, 20
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(100):
            half = next_random() % 50
            nums.append(2 * half + 2 if next_random() % 50 == 0 else 2 * half + 1)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + (2 if has_trailing_zeros(nums) else 1) + rnd) % 1000000007
    print(f"{count} lists of 100 numbers, {rounds} rounds: checksum {check}")


main()
