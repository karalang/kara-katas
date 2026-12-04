# LeetCode #3317 -- Python mirror of ways.kara: used[j] counts the ways
# to send the performers so far to exactly j stages, picked in order;
# the next one joins one of the j or opens one of the x - j left, and
# the answer sums used[j] y^j.
MOD = 1000000007


def number_of_ways(n, x, y):
    used = [0] * (x + 1)
    used[0] = 1
    for _ in range(n):
        for j in range(x, 0, -1):
            used[j] = (used[j] * j + used[j - 1] * (x - j + 1)) % MOD
        used[0] = 0
    total = 0
    power = 1
    for j in range(1, x + 1):
        power = power * y % MOD
        total = (total + used[j] * power) % MOD
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [(1, 2, 3), (5, 2, 1), (3, 3, 4), (4, 1, 5), (4, 3, 1)]
    print(show([number_of_ways(*e) for e in examples]))
    big = [(1000, 1000, 1000), (1000, 1, 1000), (1, 1000, 1000), (1000, 1000, 1), (1000, 37, 999)]
    print(show([number_of_ways(*e) for e in big]))
    seed = [3317]
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 40
        x = 1 + next_random(seed) % 40
        y = 1 + next_random(seed) % 40
        check = (check * 31 + number_of_ways(n, x, y)) % 1000000007
    print(f"2000 random events: checksum {check}")


main()
