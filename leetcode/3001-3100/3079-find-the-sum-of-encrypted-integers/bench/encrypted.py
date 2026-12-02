# LeetCode #3079 bench -- the ★ arm: each value's digits peeled off,
# the largest times the repunit of as many ones as digits.


def sum_of_encrypted_int(nums):
    total = 0
    for x in nums:
        rest = x
        largest = 0
        ones = 0
        while rest > 0:
            largest = max(largest, rest % 10)
            ones = ones * 10 + 1
            rest //= 10
        total += largest * ones
    return total


def main():
    count, size, rounds = 200, 1000, 25
    seed = 3079

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            lo = nr()
            nums.append(1 + (hi * 32768 + lo) % 1000000000)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + sum_of_encrypted_int(nums) % 1000000007 + rnd) % 1000000007
    print(f"{count} arrays of {size} values up to 10^9, {rounds} rounds: checksum {check}")


main()
