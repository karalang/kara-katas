# LeetCode #2932: Maximum Strong Pair XOR I -- the Python mirror of the ★
# arm (xor.kara): every pair tried, a number with itself included.


def maximum_strong_pair_xor(nums):
    best = 0
    for x in nums:
        for y in nums:
            if abs(x - y) <= min(x, y):
                best = max(best, x ^ y)
    return best


def main():
    seed = 2932

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{maximum_strong_pair_xor([1, 2, 3, 4, 5])} {maximum_strong_pair_xor([10, 100])} {maximum_strong_pair_xor([5, 6, 25, 30])}")
    print(f"{maximum_strong_pair_xor(list(range(1, 51)))} {maximum_strong_pair_xor([100] * 50)}")
    zero = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 50
        top = [10, 30, 100][next_random() % 3]
        nums = [1 + next_random() % top for _ in range(n)]
        best = maximum_strong_pair_xor(nums)
        if best == 0:
            zero += 1
        check = (check * 31 + best) % 1000000007
    print(f"20000 random arrays: {zero} with 0, checksum {check}")


main()
