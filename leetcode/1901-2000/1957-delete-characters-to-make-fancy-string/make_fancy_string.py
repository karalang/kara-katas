# LeetCode #1957: Delete Characters to Make Fancy String -- the ★ arm in Python


def make_fancy_string(s):
    # a character is kept unless the last two kept are both the same as it
    out = []
    last = " "
    run = 0
    for c in s:
        if c == last:
            run += 1
        else:
            last = c
            run = 1
        if run <= 2:
            out.append(c)
    return "".join(out)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_letters(n, k, stay):
    s = []
    c = next_random() % k
    for _ in range(n):
        if next_random() % stay == 0:
            c = next_random() % k
        s.append(chr(ord("a") + c))
    return "".join(s)


def fold(s):
    h = len(s)
    for b in s.encode():
        h = (h * 131 + b) % 1000000007
    return h


def main():
    global seed
    m = make_fancy_string
    print(m("leeetcode"), m("aaabaaaa"), m("aab"))
    print(m("z"), m("zz"), m("zzz"), m("qqqqqqqqqq"), m("abababab"), m("aaaxyzzzz"))
    seed = 1957
    one = "k" * 100000
    steps = []
    i = 0
    while len(steps) < 100000:
        for _ in range(1 + i % 5):
            steps.append(chr(ord("a") + i % 26))
        i += 1
    steps = "".join(steps)
    rnd = random_letters(100000, 26, 4)
    a, b, c = m(one), m(steps), m(rnd)
    print(f"the most: {len(a)} {len(b)} {len(c)}, checksum {(fold(a) * 7 + fold(b) * 3 + fold(c)) % 1000000007}")
    check = 0
    deleted = 0
    for _ in range(3000):
        n = 1 + next_random() % 20
        k = 1 + next_random() % 3
        s = random_letters(n, k, 3)
        got = m(s)
        deleted += n - len(got)
        check = (check * 31 + fold(got)) % 1000000007
    print(f"3000 random cases: {deleted} deleted, checksum {check}")


main()
