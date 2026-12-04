# LeetCode #3317 -- the bench, in Python, the same as ways.kara: used[j] counts the ways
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


def main():
    # 80 events with n and x from 501 to 1000 and y from 1 to 1000, near
    # the constraints' most, all drawn before any is answered
    seed = [3317]
    events = []
    for _ in range(80):
        n = 501 + next_random(seed) % 500
        x = 501 + next_random(seed) % 500
        y = 1 + next_random(seed) % 1000
        events.append((n, x, y))
    check = 0
    for n, x, y in events:
        check = (check * 31 + number_of_ways(n, x, y)) % 1000000007
    print(f"{len(events)} events: checksum {check}")


main()
