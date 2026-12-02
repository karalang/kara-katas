# LeetCode #1967: Number of Strings That Appear as Substrings in Word -- the ★ arm in Python


def num_of_strings(patterns, word):
    return sum(1 for p in patterns if p in word)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n, k):
    return "".join(chr(ord("a") + next_random() % k) for _ in range(n))


def main():
    global seed
    one = num_of_strings(["a", "abc", "bc", "d"], "abc")
    two = num_of_strings(["a", "b", "c"], "aaaaabbbbb")
    three = num_of_strings(["a", "a", "a"], "ab")
    print(f"{one} {two} {three}")
    edges = [
        num_of_strings(["abc"], "abc"),
        num_of_strings(["abcd"], "abc"),
        num_of_strings(["aa", "aaa", "aaaa"], "aaa"),
        num_of_strings(["yz"], "xyz"),
        num_of_strings(["ac"], "abc"),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1967
    word = random_word(100, 2)
    patterns = []
    for _ in range(50):
        i = next_random() % 100
        j = i + 1 + next_random() % (100 - i)
        patterns.append(word[i:j])
    for _ in range(50):
        ln = 1 + next_random() % 100
        patterns.append(random_word(ln, 2))
    print(f"the most: {num_of_strings(patterns, word)}")
    check = 0
    total = 0
    for _ in range(3000):
        n = 1 + next_random() % 10
        word = random_word(n, 2)
        m = 1 + next_random() % 6
        ps = []
        for _ in range(m):
            ln = 1 + next_random() % 4
            ps.append(random_word(ln, 2))
        got = num_of_strings(ps, word)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {total} found, checksum {check}")


main()
