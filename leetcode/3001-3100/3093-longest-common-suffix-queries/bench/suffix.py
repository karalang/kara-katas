# LeetCode #3093 bench -- the ★ arm's mirror: a trie of the container
# words read back to front, each node holding its best word.


def string_indices(words_container, words_query):
    children = [[-1] * 26]
    best = [0]
    lengths = [len(w) for w in words_container]
    for index, word in enumerate(words_container):
        node = 0
        if lengths[index] < lengths[best[0]]:
            best[0] = index
        for b in reversed(word.encode()):
            c = b - 97
            if children[node][c] < 0:
                children[node][c] = len(children)
                children.append([-1] * 26)
                best.append(index)
            node = children[node][c]
            if lengths[index] < lengths[best[node]]:
                best[node] = index
    ans = []
    for query in words_query:
        node = 0
        for b in reversed(query.encode()):
            nxt = children[node][b - 97]
            if nxt < 0:
                break
            node = nxt
        ans.append(best[node])
    return ans


def main():
    count, longest, size = 150000, 30, 4
    seed = 3093

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    letters = "abcdefghijklmnopqrstuvwxyz"

    def words(count, longest, size):
        out = []
        for _ in range(count):
            n = 1 + nr() % longest
            out.append("".join(letters[nr() % size] for _ in range(n)))
        return out

    container = words(count, longest, size)
    queries = words(count, longest, size)
    check = 0
    for a in string_indices(container, queries):
        check = (check * 31 + a) % 1000000007
    print(f"{count} words and {count} queries of 1 to {longest} letters: checksum {check}")


main()
