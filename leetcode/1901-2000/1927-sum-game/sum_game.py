# LeetCode #1927: Sum Game --
# the ★ arm in Python


def sum_game(num):
    half = len(num) // 2
    s = [0, 0]
    marks = [0, 0]
    for i, ch in enumerate(num):
        side = 0 if i < half else 1
        if ch == '?':
            marks[side] += 1
        else:
            s[side] += ord(ch) - ord('0')
    return (marks[0] + marks[1]) % 2 == 1 or 2 * (s[0] - s[1]) != 9 * (marks[1] - marks[0])


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def b(x):
    return "true" if x else "false"


def main():
    print(f"{b(sum_game('5023'))} {b(sum_game('25??'))} {b(sum_game('?3295???'))}")
    edges = ["11", "12", "?1?1", "??09", "??08"]
    print(" ".join(b(sum_game(e)) for e in edges))
    all_marks = "?" * 100000
    balanced = "".join('?' if i < 50000 else '9' if i < 75000 else '0' for i in range(100000))
    seed = [1927]
    wild = []
    for _ in range(100000):
        x = next_random(seed) % 15
        wild.append('?' if x < 5 else chr(ord('0') + x - 5))
    print(f"the most: {b(sum_game(all_marks))} {b(sum_game(balanced))} {b(sum_game(''.join(wild)))}")
    alice = 0
    check = 0
    for _ in range(3000):
        n = 2 * (1 + next_random(seed) % 4)
        s = []
        for _ in range(n):
            x = next_random(seed) % 14
            s.append('?' if x < 4 else chr(ord('0') + x - 4))
        wins = sum_game(''.join(s))
        if wins:
            alice += 1
        check = (check * 31 + (1 if wins else 2)) % 1000000007
    print(f"3000 random cases: {alice} won by Alice, checksum {check}")


main()
