# LeetCode #2672: Number of Adjacent Elements With the Same Color -- the ★
# arm in Python: a count of equal coloured pairs, each paint taking away
# the place's old pairs with its neighbours and adding its new ones.
# Prints the same lines as adjacent.kara.


def color_the_array(n, queries):
    colors = [0] * n
    pairs = 0
    answer = []
    for i, c in queries:
        if colors[i] != 0:
            if i > 0 and colors[i - 1] == colors[i]:
                pairs -= 1
            if i + 1 < n and colors[i + 1] == colors[i]:
                pairs -= 1
        colors[i] = c
        if i > 0 and colors[i - 1] == c:
            pairs += 1
        if i + 1 < n and colors[i + 1] == c:
            pairs += 1
        answer.append(pairs)
    return answer


seed = 2672


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def show_q(q):
    return "[" + ", ".join(f"({i}, {c})" for i, c in q) + "]"


def main():
    fixed = [
        (4, [(0, 2), (1, 2), (3, 1), (1, 1), (2, 1)]),
        (1, [(0, 100000)]),
        (3, [(0, 5), (1, 5), (1, 5), (0, 5)]),
        (3, [(0, 1), (1, 1), (2, 1), (1, 2), (1, 1)]),
        (2, [(1, 3), (0, 4), (0, 3), (1, 4)]),
        (5, [(0, 7), (1, 7), (3, 7), (4, 7), (2, 7), (2, 6)]),
    ]
    for n, queries in fixed:
        print(f"{n} {show_q(queries)} -> {show(color_the_array(n, queries))}")
    for count, most, colours in [(2000, 8, 3), (3, 1000, 5)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            q = 2000 if count == 3 else next_random() % 12 + 1
            queries = []
            for _ in range(q):
                a = next_random()
                b = next_random()
                queries.append(((a * 32768 + b) % n, next_random() % colours + 1))
            for a in color_the_array(n, queries):
                total += a
                check = (check * 1009 + a + 1) % 1000000007
        print(f"{count} runs on up to {most} places: total {total}, checksum {check}")


main()
