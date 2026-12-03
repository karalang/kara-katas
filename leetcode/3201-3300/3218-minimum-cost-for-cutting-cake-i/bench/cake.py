# Mirror of cake.kara (the ★ arm) and its bench.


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
    seed = [3218]
    cakes = []
    for _ in range(2000):
        cakes.append((costs(19, 1000, seed), costs(19, 1000, seed)))
    total = 0
    check = 0
    for _ in range(250):
        for horizontal, vertical in cakes:
            cost = minimum_cost(20, 20, horizontal, vertical)
            total += cost
            check = (check * 31 + cost) % 1000000007
    print(f"2000 cakes of 20 x 20, 250 rounds: cost sum {total}, checksum {check}")


main()
