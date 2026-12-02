"""LeetCode #2614: Prime In Diagonal -- the Python mirror of the ★ arm:
trial division up to the square root for each number on either
diagonal, the largest prime kept."""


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    return str(v)


def main():
    fixed = [
        [[1, 2, 3], [5, 6, 7], [9, 10, 11]],
        [[1, 2, 3], [5, 17, 7], [9, 11, 10]],
        [[1]],
        [[2]],
        [[4, 7], [7, 4]],
        [[4, 1, 1, 13], [1, 6, 11, 1], [1, 3, 8, 1], [9, 1, 1, 10]],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {diagonal_prime(nums)}")
    seed = [2614]
    for count, most, top in [(2000, 6, 100), (3, 300, 20000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            nums = [[next_random(seed) % top + 1 for _ in range(n)] for _ in range(n)]
            answer = diagonal_prime(nums)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} grids of up to {most} rows to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
