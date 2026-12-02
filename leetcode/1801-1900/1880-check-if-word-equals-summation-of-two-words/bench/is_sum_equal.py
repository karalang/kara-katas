# LeetCode #1880: Check if Word Equals Summation of Two Words -- the bench in
# Python: the same ★ algorithm and workload as is_sum_equal.kara.


def value(word):
    v = 0
    for b in word.encode():
        v = v * 10 + (b - 97)
    return v


def is_sum_equal(first_word, second_word, target_word):
    return value(first_word) + value(second_word) == value(target_word)


seed = 1880


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    triples = []
    for _ in range(1000):
        words = []
        for _ in range(3):
            n = 1 + next_random() % 8
            words.append("".join(chr(97 + next_random() % 10) for _ in range(n)))
        if next_random() % 2 == 0:
            words[2] = "".join(chr(97 + int(c)) for c in str(value(words[0]) + value(words[1])))
        triples.append(words)
    check = 0
    for call in range(10000000):
        w = triples[(check * 7 + call) % 1000]
        yes = is_sum_equal(w[0], w[1], w[2])
        check = (check * 31 + (2 if yes else 1)) % 1000000007
    print(f"10000000 calls: checksum {check}")


main()
