# LeetCode #2977: Minimum Cost to Convert String II -- the mirror of
# convert.kara: the rules' words numbered, Floyd-Warshall between them,
# and a DP over the source's prefixes.


def minimum_cost(source, target, original, changed, cost):
    far = (2**63 - 1) // 4
    ids = {}
    for w in original + changed:
        if w not in ids:
            ids[w] = len(ids)
    w = len(ids)
    dist = [[far] * w for _ in range(w)]
    for x in range(w):
        dist[x][x] = 0
    for i in range(len(cost)):
        x, y = ids[original[i]], ids[changed[i]]
        dist[x][y] = min(dist[x][y], cost[i])
    for k in range(w):
        for x in range(w):
            for y in range(w):
                if dist[x][k] + dist[k][y] < dist[x][y]:
                    dist[x][y] = dist[x][k] + dist[k][y]
    lengths = sorted(set(len(s) for s in original))
    n = len(source)
    best = [far] * (n + 1)
    best[0] = 0
    for i in range(n):
        if best[i] == far:
            continue
        if source[i] == target[i]:
            best[i + 1] = min(best[i + 1], best[i])
        for ln in lengths:
            if i + ln > n:
                break
            x = ids.get(source[i:i + ln])
            y = ids.get(target[i:i + ln])
            if x is not None and y is not None:
                step = dist[x][y]
                if step < far:
                    best[i + ln] = min(best[i + ln], best[i] + step)
    return -1 if best[n] == far else best[n]


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def word(n, alphabet):
    return "".join(chr(97 + next_random() % alphabet) for _ in range(n))


def case(n, alphabet, rules, wide, top):
    original, changed, cost = [], [], []
    while len(original) < rules:
        ln = 1 + next_random() % wide
        x = word(ln, alphabet)
        y = word(ln, alphabet)
        if x != y:
            original.append(x)
            changed.append(y)
            cost.append(1 + (next_random() * 32768 + next_random()) % top)
    source = word(n, alphabet)
    target = ""
    at = 0
    while at < n:
        ln = min(1 + next_random() % wide, n - at)
        if next_random() % 2 == 0:
            target += source[at:at + ln]
        else:
            target += word(ln, alphabet)
        at += ln
    return source, target, original, changed, cost


def main():
    a = minimum_cost("abcd", "acbe", ["a", "b", "c", "c", "e", "d"], ["b", "c", "b", "e", "b", "e"], [2, 5, 5, 1, 2, 20])
    b = minimum_cost("abcdefgh", "acdeeghh", ["bcd", "fgh", "thh"], ["cde", "thh", "ghh"], [1, 3, 5])
    c = minimum_cost("abcdefgh", "addddddd", ["bcd", "defgh"], ["ddd", "ddddd"], [100, 1578])
    print(f"{a} {b} {c}")
    SEED[0] = 2977
    print(minimum_cost(*case(1000, 2, 100, 4, 1000000)))
    total = 0
    none = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 20
        alphabet = 2 + next_random() % 2
        rules = next_random() % 13
        top = [3, 100, 1000000][next_random() % 3]
        paid = minimum_cost(*case(n, alphabet, rules, 3, top))
        if paid < 0:
            none += 1
        else:
            total += paid
        check = (check * 31 + paid + 1) % 1000000007
    print(f"20000 random cases: {none} impossible, cost {total}, checksum {check}")


main()
