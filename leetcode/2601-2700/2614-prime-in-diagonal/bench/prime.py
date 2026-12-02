"""LeetCode #2614: Prime In Diagonal -- the ★ arm in Python, benched:
trial division up to the square root for each diagonal number, and the
same workload as prime.kara."""


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def diagonal_prime(nums):
    n = len(nums)
    best = 0
    for i in range(n):
        for x in (nums[i][i], nums[i][n - 1 - i]):
            if x > best and is_prime(x):
                best = x
    return best


def main():
    seed = 2614

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    n = 300
    nums = [[wide() % 4000000 + 1 for _ in range(n)] for _ in range(n)]
    check = 0
    for p in range(5000):
        for _ in range(10):
            i = next_random() % n
            j = i if next_random() % 2 == 0 else n - 1 - i
            nums[i][j] = wide() % 4000000 + 1
        check = (check * 31 + diagonal_prime(nums) + p) % 1000000007
    print(f"5000 passes over a 300 by 300 grid: checksum {check}")


if __name__ == "__main__":
    main()
