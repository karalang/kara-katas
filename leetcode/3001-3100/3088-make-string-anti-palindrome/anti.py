# LeetCode #3088 -- the ★ arm's mirror: the letters sorted, and each
# place from the middle on that faces its own letter swapped with the
# next place past the middle letter's run.


def make_anti_palindrome(s):
    t = sorted(s)
    n = len(t)
    m = n // 2
    i = m
    j = m
    while j < n and t[j] == t[m]:
        j += 1
    while i < n and t[i] == t[n - 1 - i]:
        if j >= n:
            return "-1"
        t[i], t[j] = t[j], t[i]
        i += 1
        j += 1
    return "".join(t)


def digest(t):
    h = 0
    for b in t.encode():
        h = (h * 131 + b) % 1000000007
    return h


def main():
    print(f"{make_anti_palindrome('abca')} {make_anti_palindrome('abba')} {make_anti_palindrome('cccd')}")
    long = "".join("c" if i < 40000 else "b" if i < 70000 else "a" for i in range(100000))
    first = make_anti_palindrome(long)
    tall = "".join("z" if i % 2 == 0 or i < 2 else "y" for i in range(100000))
    second = make_anti_palindrome(tall)
    print(f"{len(first)} {digest(first)} {second}")
    letters = "abcdefghijklmnopqrstuvwxyz"
    seed = 3088

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    none = 0
    check = 0
    for _ in range(20000):
        size = [2, 3, 26][nr() % 3]
        n = 2 * (1 + nr() % 15)
        s = "".join(letters[nr() % size] for _ in range(n))
        t = make_anti_palindrome(s)
        if t == "-1":
            none += 1
        check = (check * 31 + digest(t)) % 1000000007
    print(f"20000 random strings: {none} with no answer, checksum {check}")


main()
