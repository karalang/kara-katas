# LeetCode #1849: Splitting a String Into Descending Consecutive Values --
# the ★ arm in Python


def rest_descends(digits, at, prev):
    if at == len(digits):
        return True
    value = 0
    for end in range(at, len(digits)):
        value = value * 10 + digits[end]
        if value == prev - 1 and rest_descends(digits, end + 1, value):
            return True
        if value >= prev:
            return False
    return False


def split_string(s):
    digits = [int(c) for c in s]
    first = 0
    for end in range(len(digits) - 1):
        first = first * 10 + digits[end]
        if first >= 10_000_000_000:
            return False
        if rest_descends(digits, end + 1, first):
            return True
    return False


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def yes(b):
    return "T" if b else "F"


def main():
    global seed
    print("".join(yes(split_string(s)) for s in ["1234", "050043", "9080701", "10009998"]))
    print("".join(yes(split_string(s)) for s in ["1", "10", "00", "21000", "2101", "0021", "9876543210"]))
    print("".join(yes(split_string(s)) for s in ["01000000000999999999", "10000000000000000000", "99999999999999999999", "98765432109876543210", "00000000000000000010"]))
    seed = 1849
    found = 0
    check = 0
    for case in range(3000):
        s = ""
        if case % 2 == 0:
            value = next_random() % 100000
            pieces = 2 + next_random() % 4
            for _ in range(pieces):
                if value < 0:
                    break
                zeros = next_random() % 3 if next_random() % 4 == 0 else 0
                s += "0" * zeros
                s += str(value)
                value -= 1
            if next_random() % 3 == 0:
                at = next_random() % len(s)
                digit = next_random() % 10
                s = s[:at] + str(digit) + s[at + 1:]
            s = s[:20]
        else:
            n = 1 + next_random() % 20
            for _ in range(n):
                digit = next_random() % 10 if next_random() % 3 == 0 else next_random() % 3
                s += str(digit)
        got = split_string(s)
        if got:
            found += 1
        check = (check * 31 + len(s) * 2 + (1 if got else 0)) % 1000000007
    print(f"3000 random cases: {found} split, checksum {check}")


main()
