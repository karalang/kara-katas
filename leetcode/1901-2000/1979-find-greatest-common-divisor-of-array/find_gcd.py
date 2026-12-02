# LeetCode #1979: Find Greatest Common Divisor of Array -- the ★ arm in Python


def find_gcd(nums):
    # the smallest and the largest in one walk, then Euclid's algorithm,
    # the larger replaced by the remainder until it is zero
    small = large = nums[0]
    for x in nums:
        small = min(small, x)
        large = max(large, x)
    a, b = large, small
    while b != 0:
        a, b = b, a % b
    return a


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{find_gcd([2, 5, 6, 9, 10])} {find_gcd([7, 5, 6, 8, 3])} {find_gcd([3, 3])}")
    edges = [find_gcd(v) for v in [[1, 1000], [1000, 1000], [12, 18], [1000, 500], [997, 991], [96, 8, 64, 56]]]
    print(" ".join(str(e) for e in edges))
    seed = 1979
    same = [1000] * 1000
    run = list(range(1, 1001))
    for i in range(len(run) - 1, 0, -1):
        j = next_random() % (i + 1)
        run[i], run[j] = run[j], run[i]
    multiples = [24 * (1 + next_random() % 40) for _ in range(1000)]
    print(f"the most: {find_gcd(same)} {find_gcd(run)} {find_gcd(multiples)}")
    check = 0
    ones = 0
    for _ in range(3000):
        n = 2 + next_random() % 9
        nums = [1 + next_random() % 60 for _ in range(n)]
        g = find_gcd(nums)
        if g == 1:
            ones += 1
        check = (check * 31 + g) % 1000000007
    print(f"3000 random cases: {ones} with no common factor, checksum {check}")


main()
