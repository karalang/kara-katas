# LeetCode #3295 -- the bench, in Python, the same as spam.kara: the
# banned words in a set, and the message words counted against it,
# stopping at the second match.


def report_spam(message, banned_words):
    banned = set(banned_words)
    matches = 0
    for word in message:
        if word in banned:
            matches += 1
            if matches == 2:
                return True
    return False


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def word_of(low, high, letters):
    length = low + next_random() % (high - low + 1)
    return "".join(chr(97 + next_random() % letters) for _ in range(length))


def main():
    global seed
    # 28 cases of 100000 message words and 100000 banned words, the
    # constraints' most, the message picked from the first half of a pool
    # of 50000 words of 6 to 15 letters and the banned words from the
    # second, then 0, 1 or 2 banned words copied into the message, all
    # drawn before any is answered; each asked both ways round, in 2
    # rounds
    seed = 3295
    pool = [word_of(6, 15, 26) for _ in range(50000)]
    cases = []
    for _ in range(28):
        message = [pool[next_random() % 25000] for _ in range(100000)]
        banned = [pool[25000 + next_random() % 25000] for _ in range(100000)]
        for _ in range(next_random() % 3):
            at = (next_random() * 32768 + next_random()) % 100000
            message[at] = banned[next_random() % 100000]
        cases.append((message, banned))
    spam = 0
    check = 0
    for _ in range(2):
        for message, banned in cases:
            for verdict in [report_spam(message, banned), report_spam(banned, message)]:
                spam += 1 if verdict else 0
                check = (check * 31 + (1 if verdict else 0) + 1) % 1000000007
    print(f"28 cases of 100000 words, both ways, 2 rounds: {spam} spam, checksum {check}")


main()
