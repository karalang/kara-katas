# LeetCode #1900: The Earliest and Latest Rounds Where Players Compete --
# the bench in Python: the ★ arm over 73080 calls, twenty times the number
# of inputs the constraints allow, every input listed once and each call's
# drawn from the checksum so far.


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
    earliest, latest = 1 << 62, 0
    for a2, b2 in next_rounds(n, a, b):
        e, l = rounds((n + 1) // 2, a2, b2, memo)
        earliest = min(earliest, e + 1)
        latest = max(latest, l + 1)
    memo[(n, a, b)] = (earliest, latest)
    return (earliest, latest)


def earliest_and_latest(n, first, second):
    return list(rounds(n, first, second, {}))


def main():
    inputs = [(n, a, b) for n in range(2, 29) for a in range(1, n) for b in range(a + 1, n + 1)]
    check = 0
    for call in range(73080):
        n, a, b = inputs[(check * 7 + call) % len(inputs)]
        r = earliest_and_latest(n, a, b)
        check = (check * 31 + r[0] * 7 + r[1]) % 1000000007
    print(f"73080 calls: checksum {check}")


main()
