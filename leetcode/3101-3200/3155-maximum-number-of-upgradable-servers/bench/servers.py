# LeetCode #3155 -- the ★ arm in Python: x upgrades fit exactly when
# x (upgrade + sell) <= money + count sell, so the most is that quotient,
# and never more than the servers there are.


def max_upgrades(count, upgrade, sell, money):
    return [min((money[i] + count[i] * sell[i]) // (upgrade[i] + sell[i]), count[i]) for i in range(len(count))]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, top, seed):
    out = []
    for _ in range(n):
        a = next_random(seed)
        b = next_random(seed)
        out.append(1 + (a * 32768 + b) % top)
    return out


def main():
    seed = [3155]
    cases = []
    for top in [100000, 10000, 1000, 100]:
        cases.append([draw(100000, top, seed) for _ in range(4)])
    total = 0
    check = 0
    for _ in range(30):
        for count, upgrade, sell, money in cases:
            for a in max_upgrades(count, upgrade, sell, money):
                total += a
                check = (check * 31 + a) % 1000000007
    print(f"4 sets of 100000 centres, 30 rounds: {total} upgrades, checksum {check}")


main()
