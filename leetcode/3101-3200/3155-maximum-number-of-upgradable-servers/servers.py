# LeetCode #3155 -- mirror of the ★ arm (a_servers.kara): x upgrades fit
# exactly when x (upgrade + sell) <= money + count sell, so the most is
# that quotient, and never more than the servers there are.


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


def summary(answer, check):
    c = check
    for a in answer:
        c = (c * 31 + a) % 1000000007
    return sum(answer), c


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{fmt(max_upgrades([4, 3], [3, 5], [4, 2], [8, 9]))} {fmt(max_upgrades([1], [2], [1], [1]))}")
    seed = [3155]
    line = []
    for top in [100000, 1000, 10]:
        count = draw(100000, top, seed)
        upgrade = draw(100000, top, seed)
        sell = draw(100000, top, seed)
        money = draw(100000, top, seed)
        total, check = summary(max_upgrades(count, upgrade, sell, money), 0)
        line.append(f"{total} ({check})")
    print(" ".join(line))
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 8
        count = draw(n, 12, seed)
        upgrade = draw(n, 12, seed)
        sell = draw(n, 12, seed)
        money = draw(n, 12, seed)
        t, check = summary(max_upgrades(count, upgrade, sell, money), check)
        total += t
    print(f"3000 random sets: {total} upgrades, checksum {check}")


main()
