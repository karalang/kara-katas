# LeetCode #3379 -- the Python mirror of the ★ arm: each place reads the
# value as many places away as its own value says, the array wrapping
# around; that place is i plus the value taken modulo n into 0..n, which
# Python's `%` gives.


def construct_transformed_array(nums):
    n = len(nums)
    return [nums[(i + nums[i]) % n] for i in range(n)]


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(values):
    total = 0
    check = 0
    for v in values:
        total += v
        check = (check * 31 + v + 101) % 1000000007
    return (total, check)


def show(v):
    if isinstance(v, tuple):
        return "(" + ", ".join(show(x) for x in v) + ")"
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    return str(v)


def main():
    examples = [[3, -2, 1, 1], [-1, 4, -1], [-5], [2, 0, -2, 4], [-100, 100, 7]]
    print(show([construct_transformed_array(nums) for nums in examples]))
    seed = [3379]
    random = [next_random(seed) % 201 - 100 for _ in range(100)]
    low = [-100] * 100
    ramp = [i - 50 for i in range(100)]
    print(show([fold(construct_transformed_array(random)), fold(construct_transformed_array(low)),
                fold(construct_transformed_array(ramp))]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = next_random(seed) % 101
        nums = [next_random(seed) % (2 * top + 1) - top for _ in range(n)]
        t, c = fold(construct_transformed_array(nums))
        total += t
        check = (check * 31 + c) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
