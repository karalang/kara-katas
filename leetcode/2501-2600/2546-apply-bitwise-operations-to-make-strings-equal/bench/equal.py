# LeetCode #2546: Apply Bitwise Operations to Make Strings Equal -- Python
# twin of bench/equal.kara: the ★ arm, possible exactly when both strings
# hold a 1 or neither does.


def make_strings_equal(s, target):
    return ("1" in s) == ("1" in target)


seed = 2546


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def sparse():
    one = -1 if next_random() % 4 == 0 else next_random() % 1000
    return "".join("1" if i == one else "0" for i in range(1000))


pairs = []
for _ in range(1000):
    s = sparse()
    target = sparse()
    pairs.append((s, target))
n = len(pairs)
check = 0
for p in range(1000):
    start = check % n
    for i in range(n):
        s, target = pairs[(start + i) % n]
        a = 1 if make_strings_equal(s, target) else 0
        check = (check * 31 + a + 100 + p) % 1000000007
print(f"1000 passes over 1000 pairs: checksum {check}")
