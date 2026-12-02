# LeetCode #2980: Check if Bitwise OR Has Trailing Zeros -- the mirror of
# zeros.kara: two or more even numbers, counted until the second.


def has_trailing_zeros(nums):
    even = 0
    for x in nums:
        if x % 2 == 0:
            even += 1
            if even == 2:
                return True
    return False


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def b(v):
    return "true" if v else "false"


def main():
    print(f"{b(has_trailing_zeros([1, 2, 3, 4, 5]))} {b(has_trailing_zeros([2, 4, 8, 16]))} {b(has_trailing_zeros([1, 3, 5, 7, 9]))}")
    odd = [2 * (i % 50) + 1 for i in range(100)]
    none = has_trailing_zeros(odd)
    odd[37] = 64
    one = has_trailing_zeros(odd)
    odd[99] = 100
    two = has_trailing_zeros(odd)
    print(f"{b(none)} {b(one)} {b(two)}")
    SEED[0] = 2980
    yes = 0
    check = 0
    for _ in range(20000):
        n = 2 + next_random() % 99
        chance = [2, 20, 200][next_random() % 3]
        nums = []
        for _ in range(n):
            half = next_random() % 50
            nums.append(2 * half + 2 if next_random() % chance == 0 else 2 * half + 1)
        found = has_trailing_zeros(nums)
        if found:
            yes += 1
        check = (check * 31 + (2 if found else 1)) % 1000000007
    print(f"20000 random lists: {yes} with trailing zeros, checksum {check}")


main()
