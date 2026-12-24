#!/usr/bin/env python3
# LeetCode #3406: Find the Lexicographically Largest String
# From the Box II -- Python mirror of the star arm: the
# largest suffix, found with the two-pointer scan over the
# bytes, cut to limit = n - num_friends + 1 letters, the
# longest a piece can be. num_friends == 1 is the whole
# word.


def answer_string(word, num_friends):
    if num_friends == 1:
        return word
    n = len(word)
    limit = n - num_friends + 1
    b = word.encode()
    i, j, k = 0, 1, 0
    while j + k < n:
        if b[i + k] == b[j + k]:
            k += 1
        elif b[i + k] < b[j + k]:
            i = max(i + k + 1, j)
            j = i + 1
            k = 0
        else:
            j = j + k + 1
            k = 0
    return word[i:min(n, i + limit)]


def fold_answer(check, ans):
    check = (check * 131 + len(ans)) % 1000000007
    for byte in ans.encode():
        check = (check * 131 + byte) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, m):
    letters = []
    for _ in range(n):
        seed, r = next_random(seed)
        letters.append(chr(ord("a") + r % m))
    return seed, "".join(letters)


def main():
    shown = [
        answer_string("dbca", 2),
        answer_string("gggg", 4),
        answer_string("a", 1),
        answer_string("z", 1),
        answer_string("ab", 1),
        answer_string("ab", 2),
        answer_string("ba", 2),
        answer_string("abc", 2),
        answer_string("abc", 3),
        answer_string("cba", 2),
        answer_string("aaaa", 2),
        answer_string("aaaa", 4),
        answer_string("dbca", 1),
        answer_string("dbca", 4),
        answer_string("azby", 2),
        answer_string("yaza", 3),
    ]
    print(" ".join(shown))
    # the big line, at the II constraint scale: the alphabet
    # cycled to 200000 letters with num_friends = 200000, so
    # every piece is a single letter and the answer is the
    # largest letter present, "z".
    big = bytes(ord("a") + i % 26 for i in range(200000)).decode()
    print(f"big case: {answer_string(big, 200000)}")
    # 2000 random cases: 1..12 letters over the first 1..4
    # letters of the alphabet, num_friends in 1..n. The
    # checksum folds each answer's length, then its bytes
    # one at a time, as
    # check = (check * 131 + got) % 1000000007.
    seed = 3406
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 4
        seed, r = next_random(seed)
        num_friends = 1 + r % n
        seed, word = random_string(seed, n, m)
        check = fold_answer(check, answer_string(word, num_friends))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
