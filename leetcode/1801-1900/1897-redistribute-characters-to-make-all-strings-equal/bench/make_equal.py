# LeetCode #1897: Redistribute Characters to Make All Strings Equal --
# the bench in Python: the ★ arm over 20000 calls on 20 lists of 100 words
# of 100 letters, built once, each call's list drawn from the checksum so
# far.


def make_equal(words):
    n = len(words)
    counts = [0] * 26
    for w in words:
        for b in w.encode():
            counts[b - 97] += 1
    return all(c % n == 0 for c in counts)


seed = 1897


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for c in range(20):
        base = [97 + next_random() % 26 for _ in range(100)]
        words = []
        for _ in range(100):
            w = list(base)
            for i in range(99, 0, -1):
                j = next_random() % (i + 1)
                w[i], w[j] = w[j], w[i]
            words.append(w)
        if c % 2 == 1:
            k = next_random() % 100
            at = next_random() % 100
            words[k][at] = 97 + next_random() % 26
        cases.append([bytes(w).decode() for w in words])
    check = 0
    for call in range(20000):
        ws = cases[(check * 7 + call) % 20]
        check = (check * 31 + (2 if make_equal(ws) else 1)) % 1000000007
    print(f"20000 calls: checksum {check}")


main()
