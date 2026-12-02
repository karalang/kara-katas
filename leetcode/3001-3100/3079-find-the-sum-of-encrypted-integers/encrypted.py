# LeetCode #3079 -- the ★ arm's mirror: each value's digits peeled off,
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
    seed = 3079

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{sum_of_encrypted_int([1, 2, 3])} {sum_of_encrypted_int([10, 21, 31])}")
    print(f"{sum_of_encrypted_int(list(range(1, 1001)))} {sum_of_encrypted_int([1000])}")
    total = 0
    check = 0
    for _ in range(20000):
        top = [9, 100, 1000][nr() % 3]
        n = 1 + nr() % 50
        nums = [1 + nr() % top for _ in range(n)]
        s = sum_of_encrypted_int(nums)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"20000 random arrays: sum {total}, checksum {check}")


main()
