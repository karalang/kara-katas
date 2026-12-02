# LeetCode #1854: Maximum Population Year -- the ★ arm in Python


def maximum_population(logs):
    change = [0] * 101
    for born, died in logs:
        change[born - 1950] += 1
        change[died - 1950] -= 1
    alive = 0
    most = 0
    year = 1950
    for i in range(101):
        alive += change[i]
        if alive > most:
            most = alive
            year = 1950 + i
    return year


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def pairs(v):
    return [[v[2 * i], v[2 * i + 1]] for i in range(len(v) // 2)]


def main():
    global seed
    print(f"{maximum_population(pairs([1993, 1999, 2000, 2010]))} {maximum_population(pairs([1950, 1961, 1960, 1971, 1970, 1981]))}")
    print(f"{maximum_population(pairs([1975, 1976]))} {maximum_population(pairs([1950, 1960, 1960, 1970]))} {maximum_population(pairs([2049, 2050]))} {maximum_population(pairs([1950, 2050, 1980, 1990, 1985, 1987]))} {maximum_population(pairs([2000, 2001, 2000, 2030, 2000, 2010]))} {maximum_population(pairs([1950, 1952, 1960, 1962, 1970, 1980, 1975, 1980, 1976, 1977]))}")
    seed = 1854
    total = 0
    for _ in range(1000):
        logs = []
        for _ in range(100):
            born = 1950 + next_random() % 100
            died = min(born + 1 + next_random() % 100, 2050)
            logs.append([born, died])
        total += maximum_population(logs)
    print(f"the most: {total}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        logs = []
        for _ in range(n):
            born = 1950 + next_random() % 20
            logs.append([born, born + 1 + next_random() % 8])
        check = (check * 31 + maximum_population(logs)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
