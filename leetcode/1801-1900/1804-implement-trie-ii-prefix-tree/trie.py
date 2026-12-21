# LeetCode #1804: Implement Trie II (Prefix Tree) -- Python mirror of the
# ★ arm: an arena trie. All nodes live in one list; children are node
# indices in a per-node dict from character to index (root is node 0).
# Each node counts how many inserted words pass through it and how many
# end exactly there, so both count queries are one walk, and erase is a
# walk decrementing both counts.


class Trie:
    def __init__(self):
        # each node: [children dict, pass count, ends count]
        self.nodes = [[{}, 0, 0]]

    def insert(self, word):
        cur = 0
        self.nodes[cur][1] += 1
        for c in word:
            nxt = self.nodes[cur][0].get(c)
            if nxt is None:
                nxt = len(self.nodes)
                self.nodes.append([{}, 0, 0])
                self.nodes[cur][0][c] = nxt
            cur = nxt
            self.nodes[cur][1] += 1
        self.nodes[cur][2] += 1

    def _walk(self, s):
        cur = 0
        for c in s:
            cur = self.nodes[cur][0].get(c)
            if cur is None:
                return None
        return cur

    def count_words_equal_to(self, word):
        node = self._walk(word)
        return 0 if node is None else self.nodes[node][2]

    def count_words_starting_with(self, prefix):
        node = self._walk(prefix)
        return 0 if node is None else self.nodes[node][1]

    def erase(self, word):
        # LeetCode guarantees the word is present.
        cur = 0
        self.nodes[cur][1] -= 1
        for c in word:
            cur = self.nodes[cur][0][c]
            self.nodes[cur][1] -= 1
        self.nodes[cur][2] -= 1


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def drawn_word(alpha):
    letters = "abcdefghijklmnopqrstuvwxyz"
    n = 1 + next_random() % 6
    return "".join(letters[next_random() % alpha] for _ in range(n))


def main():
    global seed
    # LeetCode's example: insert apple, apple; count apple/app; erase
    # apple; count apple/app again
    t = Trie()
    t.insert("apple")
    t.insert("apple")
    shown = [
        t.count_words_equal_to("apple"),
        t.count_words_starting_with("app"),
        t.count_words_equal_to("app"),
    ]
    t.erase("apple")
    shown2 = [
        t.count_words_equal_to("apple"),
        t.count_words_starting_with("app"),
    ]
    print(" ".join(map(str, shown)) + " | " + " ".join(map(str, shown2)))

    # 20000 words over 5 letters, then 20000 prefix counts and 10000 erases
    seed = 42
    big = Trie()
    words = []
    for _ in range(20000):
        w = drawn_word(5)
        big.insert(w)
        words.append(w)
    total = sum(big.count_words_starting_with(words[i]) for i in range(20000))
    for i in range(10000):
        big.erase(words[i])
    left = sum(big.count_words_starting_with(c) for c in "abcde")
    print(f"20000 words: prefix total {total}, left {left}")

    # 2000 random operation sequences over a 3-letter alphabet, so words
    # collide and share prefixes constantly; erase only words known present
    seed = 1804
    check = 0
    answers = 0
    for _ in range(2000):
        trie = Trie()
        present = []
        for _ in range(40):
            kind = next_random() % 4
            if kind == 0 or not present:
                w = drawn_word(3)
                trie.insert(w)
                present.append(w)
            elif kind == 1:
                w = drawn_word(3)
                check = (check * 131 + trie.count_words_equal_to(w)) % 1000000007
                answers += 1
            elif kind == 2:
                w = drawn_word(3)
                check = (check * 131 + trie.count_words_starting_with(w)) % 1000000007
                answers += 1
            else:
                idx = next_random() % len(present)
                w = present[idx]
                trie.erase(w)
                present[idx] = present[-1]
                present.pop()
    print(f"2000 random sequences: {answers} answers, checksum {check}")


main()
