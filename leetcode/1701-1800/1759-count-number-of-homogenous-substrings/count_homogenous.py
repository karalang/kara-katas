# LeetCode #1759: Count Number of Homogenous Substrings -- the ★ arm in
# Python, with the same harness.
MOD = 1000000007


def count_homogenous(s):
    count = 0
    run = 0
    for i in range(len(s)):
        run = run + 1 if i > 0 and s[i] == s[i - 1] else 1
        count = (count + run) % MOD
    return count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_letters(n, letters, stay):
    out = []
    last = "a"
    for i in range(n):
        if i == 0 or next_random() % 100 >= stay:
            last = chr(97 + next_random() % letters)
        out.append(last)
    return "".join(out)


def main():
    global seed
    print(f"{count_homogenous('abbcccaa')} {count_homogenous('xy')} {count_homogenous('zzzzz')}")
    print(" ".join(str(count_homogenous(s)) for s in ["a", "aabaa", "abcdefghij", "zzzazzz"]))
    seed = 1759
    same = "z" * 100000
    alternating = "ab" * 50000
    long_runs = random_letters(100000, 26, 99)
    short_runs = random_letters(100000, 3, 30)
    print(f"100000 letters: {count_homogenous(same)} {count_homogenous(alternating)} {count_homogenous(long_runs)} {count_homogenous(short_runs)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 30
        letters = 1 + next_random() % 4
        stay = next_random() % 101
        s = random_letters(n, letters, stay)
        check = (check * 31 + count_homogenous(s)) % 1000000007
    print(f"3000 random strings: checksum {check}")


main()
