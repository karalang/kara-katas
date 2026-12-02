# LeetCode #1961 bench: 100 lists of 100 random words of 1 to 20 letters
# built once, each with five strings to try, the first 10, 30 and 50 words
# joined, the 50 joined less a letter, and a random 500 letters; then
# 10^6 calls of the ★ arm, each on the list and string the checksum so far
# picks.


def is_prefix_string(s, words):
    # the words joined one at a time, `s` compared once the joined text is
    # as long as it
    joined = []
    length = 0
    for w in words:
        joined.append(w)
        length += len(w)
        if length >= len(s):
            return "".join(joined) == s
    return False


seed = 1961


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n):
    return "".join(chr(ord("a") + next_random() % 26) for _ in range(n))


lists = []
queries = []
for _ in range(100):
    words = []
    for _ in range(100):
        ln = 1 + next_random() % 20
        words.append(random_word(ln))
    fifty = "".join(words[:50])
    queries.append(["".join(words[:10]), "".join(words[:30]), fifty, fifty[:-1], random_word(500)])
    lists.append(words)
check = 0
for _ in range(1000000):
    i = check % 100
    ok = is_prefix_string(queries[i][check % 5], lists[i])
    check = (check * 31 + (7 if ok else 3)) % 1000000007
print(f"1000000 calls: checksum {check}")
