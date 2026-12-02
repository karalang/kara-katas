# LeetCode #2546: Apply Bitwise Operations to Make Strings Equal -- Python
# mirror of the ★ arm (equal.kara): possible exactly when both strings
# hold a 1 or neither does.


def make_strings_equal(s, target):
    return ("1" in s) == ("1" in target)


seed = 2546


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def bits(n, ones):
    # `ones` in 8: the chance of each character being a 1
    return "".join("1" if next_random() % 8 < ones else "0" for _ in range(n))


fixed = [("1010", "0110"), ("11", "00"), ("0", "0"), ("0", "1"), ("1", "1"), ("000", "000"), ("100", "001"), ("0001", "0000")]
for s, t in fixed:
    print(f"{s} to {t} -> {'true' if make_strings_equal(s, t) else 'false'}")
for count, most in [(2000, 8), (20, 100000)]:
    yes = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        ones = next_random() % 3
        s = bits(n, ones)
        t = bits(n, next_random() % 3)
        r = make_strings_equal(s, t)
        if r:
            yes += 1
        check = (check * 3 + (1 if r else 0)) % 1000000007
    print(f"{count} pairs of up to {most} characters: {yes} possible, checksum {check}")
