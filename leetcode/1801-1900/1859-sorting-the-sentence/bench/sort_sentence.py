# LeetCode #1859: Sorting the Sentence -- the bench in Python: the ★ arm
# over 1000000 calls on 1000 shuffled sentences of 9 words of 1 to 20
# letters, built once, each call's sentence drawn from the checksum so far.
# Each call is handed the sentence itself, not a copy.


def sort_sentence(s):
    slots = [""] * 9
    count = 0
    for word in s.split(" "):
        n = len(word)
        slots[ord(word[n - 1]) - ord("1")] = word[:n - 1]
        count += 1
    return " ".join(slots[:count])


seed = 1859


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    sentences = []
    for _ in range(1000):
        order = list(range(1, 10))
        for k in range(8, 0, -1):
            j = next_random() % (k + 1)
            order[k], order[j] = order[j], order[k]
        words = []
        for k in order:
            word = ""
            for _ in range(1 + next_random() % 20):
                r = next_random() % 52
                word += chr(65 + r if r < 26 else 71 + r)
            words.append(word + f"{k}")
        sentences.append(" ".join(words))
    check = 0
    for call in range(1000000):
        out = sort_sentence(sentences[(check * 7 + call) % 1000])
        check = (check * 31 + len(out) + ord(out[len(out) // 2])) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
