# LeetCode #3219 -- the greedy arm in Python, mirrored line for line.


def minimum_cost(m, n, horizontal, vertical):
    rows = sorted(horizontal, reverse=True)
    cols = sorted(vertical, reverse=True)
    i = 0
    j = 0
    total = 0
    while i < m - 1 or j < n - 1:
        if j == n - 1 or (i < m - 1 and rows[i] >= cols[j]):
            total += rows[i] * (j + 1)
            i += 1
        else:
            total += cols[j] * (i + 1)
            j += 1
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def costs(count, top, seed):
    return [1 + next_random(seed) % top for _ in range(count)]


def main():
    answers = [
        minimum_cost(3, 2, [1, 3], [5]),
        minimum_cost(2, 2, [7], [4]),
        minimum_cost(1, 1, [], []),
        minimum_cost(4, 1, [6, 1, 8], []),
        minimum_cost(3, 3, [4, 4], [4, 4]),
    ]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3219]
    dear = [1000] * 99999
    rows = costs(99999, 1000, seed)
    cols = costs(99999, 1000, seed)
    print(f"[{minimum_cost(100000, 100000, dear, dear)}, {minimum_cost(100000, 100000, rows, cols)}]")
    total = 0
    check = 0
    for t in range(3000):
        m = 1 + next_random(seed) % 60
        n = 1 + next_random(seed) % 60
        top = [3, 20, 1000][t % 3]
        horizontal = costs(m - 1, top, seed)
        vertical = costs(n - 1, top, seed)
        cost = minimum_cost(m, n, horizontal, vertical)
        total += cost
        check = (check * 31 + cost) % 1000000007
    print(f"3000 random cakes: cost sum {total}, checksum {check}")


main()
