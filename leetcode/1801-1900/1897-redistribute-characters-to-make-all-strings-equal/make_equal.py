# LeetCode #1897: Redistribute Characters to Make All Strings Equal --
# the ★ arm in Python


def make_equal(words):
    n = len(words)
    counts = [0] * 26
    for w in words:
        for c in w:
            counts[ord(c) - ord("a")] += 1
    return all(c % n == 0 for c in counts)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_words(seed):
    n = 1 + next_random(seed) % 6
    length = 1 + next_random(seed) % 4
    base = [chr(ord("a") + next_random(seed) % 3) for _ in range(length)]
    letters = base * n
    for i in range(len(letters) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        letters[i], letters[j] = letters[j], letters[i]
    if next_random(seed) % 2 == 0:
        at = next_random(seed) % len(letters)
        letters[at] = chr(ord("a") + next_random(seed) % 3)
    lens = [1] * n
    for _ in range(len(letters) - n):
        lens[next_random(seed) % n] += 1
    words = []
    at = 0
    for k in lens:
        words.append("".join(letters[at:at + k]))
        at += k
    return words


def show(b):
    return "true" if b else "false"


def main():
    print(f"{show(make_equal(['abc', 'aabc', 'bc']))} {show(make_equal(['ab', 'a']))}")
    edges = [["x"], ["a", "b"], ["ab", "ba"], ["aaa", "a"], ["abc", "abc", "abc"], ["a", "a", "b"]]
    print(" ".join(show(make_equal(ws)) for ws in edges))
    same = ["a" * 100 for _ in range(100)]
    off = list(same)
    off[99] = "a" * 99 + "b"
    word = "".join(chr(ord("a") + j * 7 % 26) for j in range(100))
    rotations = [word[i:] + word[:i] for i in range(100)]
    print(f"the most: {show(make_equal(same))} {show(make_equal(off))} {show(make_equal(rotations))}")
    seed = [1897]
    even = 0
    check = 0
    for _ in range(3000):
        words = random_words(seed)
        n = len(words)
        ok = make_equal(words)
        if ok:
            even += 1
        check = (check * 31 + n * 2 + (1 if ok else 0)) % 1000000007
    print(f"3000 random cases: {even} that deal out evenly, checksum {check}")


main()
