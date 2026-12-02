# LeetCode #1880: Check if Word Equals Summation of Two Words -- the ★ arm
# in Python


def value(word):
    v = 0
    for c in word:
        v = v * 10 + (ord(c) - ord("a"))
    return v


def is_sum_equal(first_word, second_word, target_word):
    return value(first_word) + value(second_word) == value(target_word)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def t(b):
    return "true" if b else "false"


def main():
    global seed
    print(" ".join(t(is_sum_equal(*w)) for w in [("acb", "cba", "cdb"), ("aaa", "a", "aab"), ("aaa", "a", "aaaa")]))
    print(" ".join(t(is_sum_equal(*w)) for w in [("b", "c", "d"), ("jjj", "b", "baaa"), ("jjj", "b", "aaa"), ("aaab", "aac", "ad")]))
    print("the most: " + " ".join(t(is_sum_equal(*w)) for w in [("jjjjjjjj", "aaaaaaab", "jjjjjjjj"), ("ejjjjjjj", "eaaaaaab", "jaaaaaaa"), ("jjjjjjjj", "jjjjjjjj", "jjjjjjji")]))
    seed = 1880
    equal = 0
    check = 0
    for _ in range(3000):
        words = []
        for _ in range(3):
            n = 1 + next_random() % 8
            words.append("".join(chr(97 + next_random() % 10) for _ in range(n)))
        if next_random() % 2 == 0:
            s = value(words[0]) + value(words[1])
            words[2] = "".join(chr(97 + int(c)) for c in str(s))
        yes = is_sum_equal(*words)
        if yes:
            equal += 1
        check = (check * 31 + (2 if yes else 1)) % 1000000007
    print(f"3000 random cases: {equal} equal, checksum {check}")


if __name__ == "__main__":
    main()
