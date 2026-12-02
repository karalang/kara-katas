# LeetCode #1813: Sentence Similarity III -- the ★ arm in Python: the words
# that agree from the front and those that agree from the back, never
# counting a word of the shorter sentence twice, must cover all of it.


def are_sentences_similar(sentence1, sentence2):
    short = sentence1.split(" ")
    long = sentence2.split(" ")
    if len(short) > len(long):
        short, long = long, short
    front = 0
    while front < len(short) and short[front] == long[front]:
        front += 1
    back = 0
    while back < len(short) - front and short[len(short) - 1 - back] == long[len(long) - 1 - back]:
        back += 1
    return front + back == len(short)


seed = 1813


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(b):
    return "true" if b else "false"


def main():
    # LeetCode's three examples
    print(*[show(are_sentences_similar(a, b)) for a, b in [("My name is Haley", "My Haley"), ("of", "A lot of words"), ("Eating right now", "Eating")]])
    # the edges
    pairs = [("Hello World", "Hello World"), ("a", "a a"), ("A B C", "A C"), ("A", "B"), ("a", "A"), ("B A", "A B"), ("a b a", "a"), ("c h p Ny", "c BDQ r h p Ny")]
    print(*[show(are_sentences_similar(a, b)) for a, b in pairs])
    # the constraints' most
    left = "ab " * 16
    right = " cd" * 16
    a = left + "x" + right
    b = left + "yz" + right
    c = "ab " + "zz" + right
    print(f"the most: {len(a)} {show(are_sentences_similar(a, b))} {show(are_sentences_similar(c, a))}")
    # 3000 random pairs
    words = ["a", "b", "A"]
    check = 0
    alike = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        long = [words[next_random() % 3] for _ in range(n)]
        cut = next_random() % n
        taken = 1 + next_random() % (n - cut)
        short = [long[k] for k in range(n) if k < cut or k >= cut + taken]
        if not short:
            short.append(long[0])
        if next_random() % 2 == 0:
            at = next_random() % len(short)
            short[at] = words[next_random() % 3]
        s1 = " ".join(short)
        s2 = " ".join(long)
        if next_random() % 2 == 0:
            answer = are_sentences_similar(s1, s2)
        else:
            answer = are_sentences_similar(s2, s1)
        if answer:
            alike += 1
        check = (check * 3 + (1 if answer else 2)) % 1000000007
    print(f"3000 random pairs: {alike} similar, checksum {check}")


main()
