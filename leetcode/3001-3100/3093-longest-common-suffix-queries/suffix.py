# LeetCode #3093 -- the ★ arm's mirror: a trie of the container words
# read back to front, each node holding its best word (shortest, then
# earliest); a query walks back to front as far as it goes.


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

    def digest(ans):
        h = 0
        for a in ans:
            h = (h * 31 + a) % 1000000007
        return h

    def show(v):
        return "[" + ", ".join(str(x) for x in v) + "]"

    first = string_indices(["abcd", "bcd", "xbcd"], ["cd", "bcd", "xyz"])
    second = string_indices(["abcdefgh", "poiuygh", "ghghgh"], ["gh", "acbfgh", "acbfegh"])
    print(f"{show(first)} {show(second)}")
    container = words(1000, 12, 2)
    queries = words(1000, 12, 2)
    long = string_indices(container, queries)
    print(f"{sum(long)} {digest(long)}")
    total = 0
    check = 0
    for _ in range(2000):
        size = [2, 3, 26][nr() % 3]
        n = 1 + nr() % 8
        q = 1 + nr() % 8
        container = words(n, 6, size)
        queries = words(q, 6, size)
        ans = string_indices(container, queries)
        total += sum(ans)
        check = (check * 31 + digest(ans)) % 1000000007
    print(f"2000 random cases: index sum {total}, checksum {check}")


main()
