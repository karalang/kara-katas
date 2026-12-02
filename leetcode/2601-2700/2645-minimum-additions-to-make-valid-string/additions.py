# LeetCode #2645: Minimum Additions to Make Valid String -- Python mirror
# of the ★ arm. A new copy of "abc" starts wherever a letter is not after
# the one before it, and each of the k copies needs 3 letters, so the
# answer is 3k minus the length.


def add_minimum(word):
    copies = 1
    for i in range(1, len(word)):
        if word[i] <= word[i - 1]:
            copies += 1
    return 3 * copies - len(word)


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    for word in ["b", "aaa", "abc", "cba", "abcabc", "ac", "bcab"]:
        print(f"{word} -> {add_minimum(word)}")
    rng = Rng(2645)
    for count, most in [(2000, 10), (3, 50)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else rng.next() % most + 1
            word = "".join("abc"[rng.next() % 3] for _ in range(n))
            a = add_minimum(word)
            total += a
            check = (check * 1009 + a) % 1000000007
        print(f"{count} words of up to {most} letters: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
