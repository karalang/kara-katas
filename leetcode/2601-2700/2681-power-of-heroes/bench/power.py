# LeetCode #2681: Power of Heroes -- benchmark. The ★ arm's sum: the
# strengths sorted, and one pass carrying the sum of the weakest that
# each strength can end, doubled at each step. The same workload as
# power.kara.

MOD = 1000000007


def sum_of_power(nums):
    xs = sorted(nums)
    total = 0
    s = 0
    for x in xs:
        total = (total + x * x % MOD * ((x + s) % MOD)) % MOD
        s = (2 * s + x) % MOD
    return total


seed = 2681


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    n = 200000
    nums = [place(1000000000) + 1 for _ in range(n)]
    check = 0
    for p in range(40):
        for _ in range(1000):
            i = place(n)
            nums[i] = place(1000000000) + 1
        check = (check * 1009 + sum_of_power(nums) + p) % MOD
    print(f"40 passes over 200000 strengths: checksum {check}")


main()
