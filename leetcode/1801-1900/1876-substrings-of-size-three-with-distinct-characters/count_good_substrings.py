# LeetCode #1876: Substrings of Size Three with Distinct Characters -- the
# ★ arm in Python


def count_good_substrings(s):
    good = 0
    for i in range(len(s) - 2):
        a, b, c = s[i], s[i + 1], s[i + 2]
        if a != b and b != c and a != c:
            good += 1
    return good


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{count_good_substrings('xyzzaz')} {count_good_substrings('aababcabc')}")
    print(" ".join(str(count_good_substrings(x)) for x in ["a", "ab", "abc", "aba", "abab", "abcdefghijklmnopqrstuvwxyz"]))
    same = "q" * 100
    around = "".join(chr(ord("a") + i % 26) for i in range(100))
    turns = "".join("xyz"[i % 3] for i in range(100))
    print(f"the most: {count_good_substrings(same)} {count_good_substrings(around)} {count_good_substrings(turns)}")
    seed = 1876
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 30
        letters = 2 + next_random() % 25
        s = "".join(chr(ord("a") + next_random() % letters) for _ in range(n))
        good = count_good_substrings(s)
        total += good
        check = (check * 31 + good + 1) % 1000000007
    print(f"3000 random strings: {total} good substrings, checksum {check}")


if __name__ == "__main__":
    main()
