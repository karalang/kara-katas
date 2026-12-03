# LeetCode #3295 -- Python mirror of spam.kara: the banned words in a
# set, and the message words counted against it, stopping at the second
# match.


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


def show(values):
    return "[" + ", ".join("true" if v else "false" for v in values) + "]"


def main():
    global seed
    examples = [
        ("hello world leetcode", "world hello"),
        ("hello programming fun", "world programming leetcode"),
        ("spam spam", "spam"),
        ("x y", "x x"),
        ("abc abcd", "abc ab"),
    ]
    print(show([report_spam(m.split(" "), b.split(" ")) for m, b in examples]))
    seed = 3295
    message = [word_of(6, 15, 26) for _ in range(100000)]
    banned = [word_of(6, 15, 26) for _ in range(100000)]
    big = [report_spam(message, banned)]
    message[31415] = banned[27182]
    big.append(report_spam(message, banned))
    message[92653] = banned[99999]
    big.append(report_spam(message, banned))
    print(show(big))
    spam = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random() % 6
        message = [word_of(1, 2, 3) for _ in range(m)]
        b = 1 + next_random() % 6
        banned = [word_of(1, 2, 3) for _ in range(b)]
        verdict = 1 if report_spam(message, banned) else 0
        spam += verdict
        check = (check * 31 + verdict + 1) % 1000000007
    print(f"3000 random cases: {spam} spam, checksum {check}")


main()
