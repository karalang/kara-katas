# LeetCode #1967 bench: 100 words of 100 letters from `ab` drawn once, each
# with 100 patterns, 50 pieces of the word and 50 random strings of up to
# 100 letters; then 20000 calls of the ★ arm, each on the word and patterns
# the checksum so far picks.


def num_of_strings(patterns, word):
    # each pattern tested with `in`, the patterns that pass counted
    return sum(1 for p in patterns if p in word)


seed = 1967


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n):
    return "".join(chr(ord("a") + next_random() % 2) for _ in range(n))


words = []
sets = []
for _ in range(100):
    word = random_word(100)
    patterns = []
    for _ in range(50):
        i = next_random() % 100
        j = i + 1 + next_random() % (100 - i)
        patterns.append(word[i:j])
    for _ in range(50):
        ln = 1 + next_random() % 100
        patterns.append(random_word(ln))
    words.append(word)
    sets.append(patterns)
check = 0
for _ in range(20000):
    k = check % 100
    check = (check * 31 + num_of_strings(sets[k], words[k])) % 1000000007
print(f"20000 calls: checksum {check}")
