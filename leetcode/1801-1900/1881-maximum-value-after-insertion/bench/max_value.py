# LeetCode #1881: Maximum Value after Insertion -- the bench in Python: the
# same ★ algorithm and workload as max_value.kara.


def max_value(n, x):
    b = n.encode()
    digit = 48 + x
    negative = b[0] == 45
    at = 1 if negative else 0
    while at < len(b):
        if (negative and b[at] > digit) or (not negative and b[at] < digit):
            break
        at += 1
    out = list(n)
    out.insert(at, chr(digit))
    return "".join(out)


seed = 1881


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    numbers = []
    for _ in range(200):
        s = []
        if next_random() % 2 == 0:
            s.append("-")
        s.append(chr(49 + next_random() % 9))
        for _ in range(1, 10000):
            s.append(chr(48 + next_random() % 10))
        numbers.append("".join(s))
    check = 0
    for call in range(10000):
        n = numbers[(check * 7 + call) % 200]
        out = max_value(n, 1 + check % 9)
        b = out.encode()
        check = (check * 31 + len(out) + b[check % len(out)]) % 1000000007
    print(f"10000 calls: checksum {check}")


main()
