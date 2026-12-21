# LeetCode #1804 bench -- Python: the ★ arm: an arena trie. All nodes
# live in one list; children are node indices in a per-node dict from
# character to index (root is node 0). Each node counts how many inserted
# words pass through it and how many end exactly there.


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
        cur = 0
        self.nodes[cur][1] -= 1
        for c in word:
            cur = self.nodes[cur][0][c]
            self.nodes[cur][1] -= 1
        self.nodes[cur][2] -= 1


seed = 1804


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def drawn_word(alpha):
    letters = "abcdefghijklmnopqrstuvwxyz"
    n = 1 + next_random() % 10
    return "".join(letters[next_random() % alpha] for _ in range(n))


def main():
    # 100000 drawn words over 8 letters; insert all, count prefixes for
    # all, erase half, count again. Checksum folds every answer.
    words = [drawn_word(8) for _ in range(100000)]
    trie = Trie()
    for w in words:
        trie.insert(w)
    check = 0
    for w in words:
        check = (check * 131 + trie.count_words_starting_with(w)) % 1000000007
    for i in range(50000):
        trie.erase(words[i])
    for i in range(50000, 100000):
        check = (check * 131 + trie.count_words_equal_to(words[i])) % 1000000007
    print(f"100000 words inserted, counted, half erased: checksum {check}")


main()
