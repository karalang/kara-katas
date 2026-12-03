# LeetCode #1859: Sorting the Sentence -- the ★ arm in Python


def sort_sentence(s):
    slots = [""] * 9
    count = 0
    for word in s.split(" "):
        n = len(word)
        slots[ord(word[n - 1]) - ord("1")] = word[:n - 1]
        count += 1
    return " ".join(slots[:count])


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(sort_sentence("is2 sentence4 This1 a3"))
    print(sort_sentence("Myself2 Me1 I4 and3"))
    print(sort_sentence("a1"))
    print(sort_sentence("i9 h8 g7 f6 e5 d4 c3 b2 a1"))
    print(sort_sentence("A1 B2 C3 D4 E5 F6 G7 H8 I9"))
    print(sort_sentence("Z2 z1"))
    long = sort_sentence("Kata" * 49 + "abc1")
    print(f"{len(long)} {long[:6]} {long[len(long) - 6:]}")
    letters = "AbCdEfGhI"
    words = [letters[k - 1] * 21 + f"{k}" for k in [4, 8, 1, 6, 3, 9, 2, 7, 5]]
    print(f"the most: {sort_sentence(' '.join(words))}")
    seed = 1859
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 9
        order = list(range(1, n + 1))
        for k in range(n - 1, 0, -1):
            j = next_random() % (k + 1)
            order[k], order[j] = order[j], order[k]
        shuffled = []
        for k in order:
            word = ""
            for _ in range(1 + next_random() % 5):
                r = next_random() % 52
                word += chr(65 + r if r < 26 else 71 + r)
            shuffled.append(word + f"{k}")
        for b in sort_sentence(" ".join(shuffled)).encode():
            check = (check * 31 + b) % 1000000007
        check = (check * 31 + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
