# LeetCode #2965: Find Missing and Repeated Values -- Python mirror of
# values.kara (★): a count for every value from 1 to n^2; the repeated
# one is counted twice and the missing one never.


def find_missing_and_repeated_values(grid):
    n = len(grid)
    seen = [0] * (n * n + 1)
    for row in grid:
        for x in row:
            seen[x] += 1
    answer = [0, 0]
    for v in range(1, n * n + 1):
        if seen[v] == 2:
            answer[0] = v
        elif seen[v] == 0:
            answer[1] = v
    return answer


seed = 2965


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n):
    values = list(range(1, n * n + 1))
    for i in range(n * n - 1, 0, -1):
        j = next_random() % (i + 1)
        values[i], values[j] = values[j], values[i]
    gone = next_random() % (n * n)
    twice = (gone + 1 + next_random() % (n * n - 1)) % (n * n)
    values[gone] = values[twice]
    return [values[r * n:r * n + n] for r in range(n)]


def main():
    count, rounds = 2000, 5
    grids = [draw(50) for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for grid in grids:
            found = find_missing_and_repeated_values(grid)
            check = (check * 31 + found[0] * 101 + found[1] + rnd) % 1000000007
    print(f"{count} grids of 50 x 50, {rounds} rounds: checksum {check}")


main()
