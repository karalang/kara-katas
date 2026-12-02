# LeetCode #2672: Number of Adjacent Elements With the Same Color -- the ★
# arm in Python, benched: a count of equal coloured pairs, each paint
# taking away the place's old pairs and adding its new ones; the same
# workload as adjacent.kara.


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


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    n = 200000
    q = 1000000
    queries = []
    for _ in range(q):
        i = place(n)
        c = next_random() % 4 + 1
        queries.append((i, c))
    check = 0
    for pass_ in range(20):
        for _ in range(1000):
            k = place(q)
            i = place(n)
            c = next_random() % 4 + 1
            queries[k] = (i, c)
        answer = color_the_array(n, queries)
        check = (check * 1009 + sum(answer) + pass_) % 1000000007
        for j in range(0, q, 1000):
            check = (check * 31 + answer[j]) % 1000000007
    print(f"20 passes over 1000000 queries on 200000 places: checksum {check}")


main()
