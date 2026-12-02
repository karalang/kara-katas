# LeetCode #2942 bench -- mirror of words.kara: each word asked whether
# it contains the letter.


def find_words_containing(words, x):
    return [i for i, word in enumerate(words) if x in word]


seed = 2942


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


LETTERS = "abcdefghijklmnopqrstuvwxyz"


def main():
    count, rounds = 4000, 50
    cases = []
    for _ in range(count):
        words = ["".join(LETTERS[next_random() % 26] for _ in range(50)) for _ in range(50)]
        x = LETTERS[next_random() % 26]
        cases.append((words, x))
    check = 0
    for rnd in range(rounds):
        for words, x in cases:
            check = (check * 31 + len(find_words_containing(words, x)) + rnd) % 1000000007
    print(f"{count} cases of 50 words, {rounds} rounds: checksum {check}")


main()
