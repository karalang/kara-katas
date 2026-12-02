# LeetCode #2682: Find the Losers of the Circular Game -- the mirror of
# losers.kara. The ball is followed round the circle, each friend who
# gets it marked, until it reaches a friend already marked; the friends
# never marked are the losers.


def circular_game_losers(n, k):
    got = [False] * n
    at = 0
    turn = 1
    while not got[at]:
        got[at] = True
        at = (at + turn * k) % n
        turn += 1
    return [f + 1 for f in range(n) if not got[f]]


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [(5, 2), (4, 4), (1, 1), (2, 1), (6, 3), (50, 1)]
    for n, k in fixed:
        print(f"{n} {k} -> {show(circular_game_losers(n, k))}")
    total = check = 0
    for n in range(1, 51):
        for k in range(1, n + 1):
            for f in circular_game_losers(n, k):
                total += 1
                check = (check * 1009 + f) % 1000000007
            check = (check * 1009 + n * 100 + k) % 1000000007
    print(f"every game of up to 50 friends: {total} losers, checksum {check}")


main()
