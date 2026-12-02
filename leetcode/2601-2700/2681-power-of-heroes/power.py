# LeetCode #2681: Power of Heroes -- the mirror of power.kara. With the
# strengths sorted, a group whose strongest is nums[i] has power
# nums[i]^2 times its weakest; the weakest is nums[i] alone or some
# nums[j], j < i, with the i - j - 1 heroes between free to join, so the
# sum of those weakest is carried as s, doubled at each step.

MOD = 1000000007


def sum_of_power(nums):
    xs = sorted(nums)
    total = 0
    s = 0
    for x in xs:
        x %= MOD
        total = (total + x * x % MOD * ((x + s) % MOD)) % MOD
        s = (2 * s + x) % MOD
    return total


seed = 2681


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        [2, 1, 4],
        [1, 1, 1],
        [5],
        [1000000000],
        [3, 3, 2, 2],
        [1000000000, 999999999, 1, 2],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {sum_of_power(nums)}")
    for count, most, top in [(2000, 10, 50), (3, 16, 1000000000)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            nums = [(next_random() * 32768 + next_random()) % top + 1 for _ in range(n)]
            a = sum_of_power(nums)
            total += a
            check = (check * 1009 + a) % MOD
        print(f"{count} arrays of up to {most} heroes: total {total}, checksum {check}")


main()
