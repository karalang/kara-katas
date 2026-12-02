# LeetCode #1900: The Earliest and Latest Rounds Where Players Compete --
# the ★ arm in Python


def next_rounds(n, a, b):
    def place(w, x, y):
        if w < a:
            return (x + 1, y)
        if w < b:
            return (x, y + 1)
        return (x, y)

    reach = [(0, 0)]
    for p in range(1, n // 2 + 1):
        q = n + 1 - p
        if p in (a, b) or q in (a, b):
            continue
        nxt = []
        for x, y in reach:
            for w in (p, q):
                pair = place(w, x, y)
                if pair not in nxt:
                    nxt.append(pair)
        reach = nxt
    if n % 2 == 1:
        c = (n + 1) // 2
        if c != a and c != b:
            reach = [place(c, x, y) for x, y in reach]
    return [(x + 1, x + y + 2) for x, y in reach]


def rounds(n, a, b, memo):
    if a + b == n + 1:
        return (1, 1)
    if (n, a, b) in memo:
        return memo[(n, a, b)]
    earliest, latest = float("inf"), 0
    for a2, b2 in next_rounds(n, a, b):
        e, l = rounds((n + 1) // 2, a2, b2, memo)
        earliest = min(earliest, e + 1)
        latest = max(latest, l + 1)
    memo[(n, a, b)] = (earliest, latest)
    return (earliest, latest)


def earliest_and_latest(n, first, second):
    return list(rounds(n, first, second, {}))


def main():
    print(f"{earliest_and_latest(11, 2, 4)} {earliest_and_latest(5, 1, 5)}")
    edges = [(2, 1, 2), (3, 1, 2), (3, 1, 3), (4, 1, 2), (6, 1, 2), (28, 1, 28), (28, 1, 2)]
    print(" ".join(str(earliest_and_latest(*e)) for e in edges))
    print(f"the most: {earliest_and_latest(28, 14, 15)} {earliest_and_latest(28, 13, 16)} {earliest_and_latest(28, 13, 15)} {earliest_and_latest(28, 5, 20)}")
    cases = 0
    first = 0
    check = 0
    for n in range(2, 29):
        for a in range(1, n):
            for b in range(a + 1, n + 1):
                r = earliest_and_latest(n, a, b)
                cases += 1
                if r[0] == 1:
                    first += 1
                check = (check * 31 + r[0] * 7 + r[1]) % 1000000007
    print(f"every input, {cases} of them: {first} meeting in the first round, checksum {check}")


main()
