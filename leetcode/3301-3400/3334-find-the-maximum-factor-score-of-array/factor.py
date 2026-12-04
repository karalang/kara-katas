# LeetCode #3334 -- the ★ arm in Python: the gcd and the lcm of every
# prefix and of every suffix; taking out the number at `i` leaves the
# prefix before it joined with the suffix after it.


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def lcm(a, b):
    return a // gcd(a, b) * b


def max_score(nums):
    n = len(nums)
    prefix_gcd = [0] * (n + 1)
    prefix_lcm = [1] * (n + 1)
    for i in range(n):
        prefix_gcd[i + 1] = gcd(prefix_gcd[i], nums[i])
        prefix_lcm[i + 1] = lcm(prefix_lcm[i], nums[i])
    suffix_gcd = [0] * (n + 1)
    suffix_lcm = [1] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix_gcd[i] = gcd(suffix_gcd[i + 1], nums[i])
        suffix_lcm[i] = lcm(suffix_lcm[i + 1], nums[i])
    best = prefix_gcd[n] * prefix_lcm[n]
    for i in range(n):
        g = gcd(prefix_gcd[i], suffix_gcd[i + 1])
        l = lcm(prefix_lcm[i], suffix_lcm[i + 1])
        best = max(best, g * l)
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [[2, 4, 8, 16], [1, 2, 3, 4, 5], [3], [1], [7, 14], list(range(1, 31))]
    print(show([max_score(nums) for nums in examples]))
    seed = [3334]
    lone = [30] * 100
    lone[57] = 29
    random = [1 + next_random(seed) % 30 for _ in range(100)]
    big = [[30] * 100, lone, random]
    print(show([max_score(nums) for nums in big]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 12
        base = 1 + next_random(seed) % 6
        top = 1 + next_random(seed) % (30 // base)
        nums = [base * (1 + next_random(seed) % top) for _ in range(n)]
        score = max_score(nums)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
