# LeetCode #2660: Determine the Winner of a Bowling Game -- the ★ arm in
# Python, benched: each turn doubled when either of the player's two
# turns before it was a strike, the totals compared, and the same
# workload as bowling.kara.

seed = 2660


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def pins():
    return 10 if next_random() % 10 < 3 else next_random() % 10


def score(p):
    total = 0
    for i in range(len(p)):
        doubled = (i >= 1 and p[i - 1] == 10) or (i >= 2 and p[i - 2] == 10)
        total += 2 * p[i] if doubled else p[i]
    return total


def is_winner(p1, p2):
    a = score(p1)
    b = score(p2)
    if a > b:
        return 1
    if b > a:
        return 2
    return 0


def main():
    n = 200000
    one = [pins() for _ in range(n)]
    two = list(one)
    check = 0
    for p in range(150):
        for _ in range(10):
            i = place(n)
            one[i] = pins()
            j = place(n)
            two[j] = pins()
        answer = is_winner(one, two)
        check = (check * 1009 + answer + p) % 1000000007
    print(f"150 passes over two games of 200000 turns: checksum {check}")


main()
