# LeetCode #1881: Maximum Value after Insertion -- the ★ arm in Python


def max_value(n, x):
    digit = str(x)
    negative = n[0] == "-"
    at = 1 if negative else 0
    while at < len(n):
        if (negative and n[at] > digit) or (not negative and n[at] < digit):
            break
        at += 1
    return n[:at] + digit + n[at:]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{max_value('99', 9)} {max_value('-13', 2)}")
    print(" ".join(max_value(s, x) for s, x in [("5", 7), ("5", 3), ("-5", 7), ("-5", 3), ("4444", 4), ("-4444", 4), ("1111", 9), ("-9999", 1)]))
    nines = "9" * 100000
    seed = 1881
    digits = [chr(ord("1") + next_random() % 9)]
    for _ in range(1, 100000):
        digits.append(chr(ord("0") + next_random() % 10))
    digits = "".join(digits)
    negative = "-" + digits
    parts = []
    for s, x in [(nines, 9), (nines, 1), (digits, 5), (negative, 5)]:
        out = max_value(s, x)
        h = 0
        for b in out.encode():
            h = (h * 31 + b) % 1000000007
        parts.append(f"{len(out)}:{h}")
    print("the most: " + " ".join(parts))
    check = 0
    for _ in range(3000):
        length = 1 + next_random() % 12
        s = ""
        if next_random() % 2 == 0:
            s += "-"
        s += chr(ord("1") + next_random() % 9)
        for _ in range(1, length):
            s += chr(ord("0") + next_random() % 10)
        x = 1 + next_random() % 9
        for b in max_value(s, x).encode():
            check = (check * 31 + b) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
