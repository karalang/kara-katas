# LeetCode #3297 -- Python mirror of rearranged.kara: for each start the
# window grows until it holds every letter of word2 as often; every
# longer end works too, and the end never moves back.


def valid_substring_count(word1, word2):
    need = [0] * 26
    for c in word2.encode():
        need[c - 97] += 1
    missing = len(word2)
    text = word1.encode()
    n = len(text)
    count = 0
    end = 0
    for start in range(n):
        while end < n and missing > 0:
            c = text[end] - 97
            if need[c] > 0:
                missing -= 1
            need[c] -= 1
            end += 1
        if missing > 0:
            break
        count += n - end + 1
        c = text[start] - 97
        need[c] += 1
        if need[c] > 0:
            missing += 1
    return count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def text_of(length, letters):
    return "".join(chr(97 + next_random() % letters) for _ in range(length))


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [("bcca", "abc"), ("abcabc", "abc"), ("abcabc", "aaabc"), ("ab", "abc"), ("aaaa", "a")]
    print(show([valid_substring_count(w1, w2) for w1, w2 in examples]))
    seed = 3297
    text = text_of(100000, 3)
    short = text_of(10, 3)
    long = text_of(10000, 3)
    big = [
        valid_substring_count(text, short),
        valid_substring_count(text, long),
        valid_substring_count("a" * 100000, "a" * 10000),
    ]
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 12
        word1 = text_of(n, 3)
        m = 1 + next_random() % 4
        word2 = text_of(m, 3)
        count = valid_substring_count(word1, word2)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random cases: substring sum {total}, checksum {check}")


main()
