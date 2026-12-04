# LeetCode #3379 -- the bench in Python, the ★ arm: each place reads the
# value as many places away as its own value says, the array wrapping
# around; that place is i plus the value taken modulo n into 0..n, which
# Python's `%` gives.


def construct_transformed_array(nums):
    n = len(nums)
    return [nums[(i + nums[i]) % n] for i in range(n)]


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 values from -100 to 100, the constraints' most, drawn once; then
    # 800000 rounds, the r-th drawing one value anew and transforming the
    # array again, its values summed
    seed = [3379]
    nums = [next_random(seed) % 201 - 100 for _ in range(100)]
    total = 0
    check = 0
    for r in range(800000):
        nums[r % 100] = next_random(seed) % 201 - 100
        result = construct_transformed_array(nums)
        got = sum(result)
        total += got
        check = (check * 31 + got + 10001) % 1000000007
    print(f"800000 rounds over 100 values: sum {total}, checksum {check}")


main()
