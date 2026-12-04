# LeetCode #3320 -- the ★ arm in Python: a table by Bob's last creature
# and his lead over Alice, offset by n; each round every state passes to
# the two creatures Bob may play next; at the end the states with a lead
# above 0 are summed, modulo 10^9 + 7.

MODULUS = 1000000007


def creature(c):
    return {"F": 0, "W": 1}.get(c, 2)


def point(bob, alice):
    if bob == alice:
        return 0
    if bob == (alice + 1) % 3:
        return 1
    return -1


def count_winning_sequences(s):
    alice = [creature(c) for c in s]
    n = len(alice)
    width = 2 * n + 1
    ways = [[0] * width for _ in range(3)]
    for b in range(3):
        ways[b][n + point(b, alice[0])] = 1
    for i in range(1, n):
        nxt = [[0] * width for _ in range(3)]
        for last in range(3):
            for lead in range(width):
                w = ways[last][lead]
                if w == 0:
                    continue
                for b in range(3):
                    if b != last:
                        to = lead + point(b, alice[i])
                        nxt[b][to] = (nxt[b][to] + w) % MODULUS
        ways = nxt
    total = 0
    for b in range(3):
        for lead in range(n + 1, width):
            total = (total + ways[b][lead]) % MODULUS
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_rounds(seed, n):
    letters = ["F", "W", "E"]
    return "".join(letters[next_random(seed) % 3] for _ in range(n))


def fmt(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def main():
    examples = ["FFF", "FWEFW", "F", "WE", "FWEFWEFWE"]
    print(fmt([count_winning_sequences(s) for s in examples]))
    seed = [3320]
    all_f = "F" * 1000
    turns = "FWE" * 333 + "F"
    drawn = random_rounds(seed, 1000)
    print(fmt([count_winning_sequences(s) for s in [all_f, turns, drawn]]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 60
        s = random_rounds(seed, n)
        ways = count_winning_sequences(s)
        total += ways
        check = (check * 31 + ways) % 1000000007
    print(f"2000 random games: sum {total}, checksum {check}")


main()
