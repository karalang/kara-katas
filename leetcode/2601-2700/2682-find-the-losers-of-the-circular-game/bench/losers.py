# LeetCode #2682: Find the Losers of the Circular Game -- benchmark. The
# ★ arm's game: the ball followed round the circle, each friend who gets
# it marked, until it reaches one already marked. The same workload as
# losers.kara.


def circular_game_losers(n, k):
    got = [False] * n
    at = 0
    turn = 1
    while not got[at]:
        got[at] = True
        at = (at + turn * k) % n
        turn += 1
    losers = []
    for f in range(n):
        if not got[f]:
            losers.append(f + 1)
    return losers


seed = 2682


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    check = 0
    for n in range(1, 3001):
        for _ in range(30):
            k = next_random() % n + 1
            losers = circular_game_losers(n, k)
            check = (check * 1009 + len(losers) * 7 + sum(losers)) % 1000000007
    print(f"90000 games of up to 3000 friends: checksum {check}")


main()
