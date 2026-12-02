# LeetCode #1946: Largest Number After Mutating Substring -- the ★ arm in Python


def maximum_number(num, change):
    # one pass: the substring opens at the first digit `change` raises and
    # closes for good at the first one after it that `change` lowers
    out = []
    opened = closed = False
    for c in num:
        d = ord(c) - ord("0")
        to = change[d]
        if not opened and to > d:
            opened = True
        elif opened and to < d:
            closed = True
        out.append(chr(ord("0") + to) if opened and not closed else c)
    return "".join(out)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_digits(n, top):
    return "".join(chr(ord("0") + next_random() % top) for _ in range(n))


def random_change():
    return [next_random() % 10 for _ in range(10)]


def fold_digits(s):
    h = 0
    for b in s.encode():
        h = (h * 31 + (b - ord("0")) + 1) % 1000000007
    return h


def main():
    global seed
    a = maximum_number("132", [9, 8, 5, 0, 3, 6, 4, 2, 6, 8])
    b = maximum_number("021", [9, 4, 3, 5, 7, 2, 1, 9, 0, 6])
    c = maximum_number("5", [1, 4, 7, 5, 3, 2, 5, 6, 9, 4])
    print(a, b, c)
    same = list(range(10))
    raise_one = same[:]
    raise_one[1] = 9
    raise_one[4] = 1
    keep = same[:]
    keep[1] = 2
    last = same[:]
    last[4] = 5
    print(maximum_number("12345", same), maximum_number("000", [9] * 10), maximum_number("4141", raise_one),
          maximum_number("1515", keep), maximum_number("334", last))
    seed = 1946
    long = random_digits(100000, 10)
    change = random_change()
    nines = "9" * 100000
    lower = same[:]
    lower[9] = 8
    print(f"the most: {fold_digits(maximum_number(long, change))} {fold_digits(maximum_number(nines, lower))}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 10
        s = random_digits(n, 5)
        change = random_change()
        check = (check * 31 + fold_digits(maximum_number(s, change))) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
