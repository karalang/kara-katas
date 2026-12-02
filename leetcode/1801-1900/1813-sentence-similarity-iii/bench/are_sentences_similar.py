# LeetCode #1813: Sentence Similarity III -- the bench in Python: the ★ arm
# over 5 * 10^6 calls on 1000 pairs of sentences of up to 20 words, built
# once and drawn from the checksum so far.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    words = ["a", "b", "A"]
    seed = [1813]
    pairs = []
    for _ in range(1000):
        n = 1 + next_random(seed) % 20
        long = [words[next_random(seed) % 3] for _ in range(n)]
        cut = next_random(seed) % n
        taken = next_random(seed) % (n - cut + 1)
        short = [long[k] for k in range(n) if k < cut or k >= cut + taken]
        if not short:
            short.append(long[0])
        if next_random(seed) % 2 == 0:
            at = next_random(seed) % len(short)
            short[at] = words[next_random(seed) % 3]
        pairs.append((" ".join(short), " ".join(long)))
    check = 0
    for call in range(5000000):
        a, b = pairs[(check + call) % 1000]
        answer = are_sentences_similar(a, b) if call % 2 == 0 else are_sentences_similar(b, a)
        check = (check * 3 + (1 if answer else 2)) % 1000000007
    print(f"5000000 calls: checksum {check}")


main()
