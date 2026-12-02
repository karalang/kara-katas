# LeetCode #1955: Count Number of Special Subsequences -- the ★ arm in Python

MOD = 1000000007


def count_special_subsequences(nums):
    zeros = ones = twos = 0
    for x in nums:
        if x == 0:
            zeros = (2 * zeros + 1) % MOD
        elif x == 1:
            ones = (2 * ones + zeros) % MOD
        else:
            twos = (2 * twos + ones) % MOD
    return twos


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    c = count_special_subsequences
    print(c([0, 1, 2, 2]), c([2, 2, 0, 0]), c([0, 1, 2, 0, 1, 2]))
    print(c([0, 1, 2]), c([0]), c([2, 1, 0]), c([0, 0, 1, 1, 2, 2]), c([1, 0, 1, 2, 0, 2]))
    seed = 1955
    blocks = [0 if i < 33334 else 1 if i < 66667 else 2 for i in range(100000)]
    cycle = [i % 3 for i in range(100000)]
    rnd = [next_random() % 3 for _ in range(100000)]
    print(f"the most: {c(blocks)} {c(cycle)} {c(rnd)}")
    check = 0
    none = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        nums = [next_random() % 3 for _ in range(n)]
        got = c(nums)
        if got == 0:
            none += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {none} with none, checksum {check}")


main()
