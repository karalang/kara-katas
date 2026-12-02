# LeetCode #2976: Minimum Cost to Convert String I -- the mirror of
# convert.kara: Floyd-Warshall on the 26 letters, then the cheapest
# change summed over the places where the words differ.


def minimum_cost(source, target, original, changed, cost):
    far = (2**63 - 1) // 4
    dist = [[far] * 26 for _ in range(26)]
    for x in range(26):
        dist[x][x] = 0
    for i in range(len(cost)):
        a = ord(original[i]) - ord('a')
        b = ord(changed[i]) - ord('a')
        dist[a][b] = min(dist[a][b], cost[i])
    for k in range(26):
        for x in range(26):
            for y in range(26):
                if dist[x][k] + dist[k][y] < dist[x][y]:
                    dist[x][y] = dist[x][k] + dist[k][y]
    total = 0
    for p in range(len(source)):
        step = dist[ord(source[p]) - 97][ord(target[p]) - 97]
        if step == far:
            return -1
        total += step
    return total


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def letter(k):
    return chr(97 + k)


def case(n, alphabet, rules, top):
    source = "".join(letter(next_random() % alphabet) for _ in range(n))
    target = "".join(letter(next_random() % alphabet) for _ in range(n))
    original, changed, cost = [], [], []
    for _ in range(rules):
        a = next_random() % alphabet
        b = (a + 1 + next_random() % (alphabet - 1)) % alphabet
        original.append(letter(a))
        changed.append(letter(b))
        cost.append(1 + (next_random() * 32768 + next_random()) % top)
    return source, target, original, changed, cost


def main():
    count, rounds = 100, 3
    SEED[0] = 2976
    cases = [case(100000, 26, 2000, 1000000) for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for c in cases:
            check = (check * 31 + minimum_cost(*c) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases of 100000 letters and 2000 rules, {rounds} rounds: checksum {check}")


main()
