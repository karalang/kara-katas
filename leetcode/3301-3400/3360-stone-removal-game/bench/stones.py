# LeetCode #3360 -- the bench in Python, the ★ arm: the game played out. Alice
# takes 10, then each turn takes one fewer than the turn before; the
# player who cannot take as many as is due loses. Alice wins when Bob is
# the one left unable to move.


def can_alice_win(n):
    left = n
    take = 10
    alice = True
    while left >= take:
        left -= take
        take -= 1
        alice = not alice
    return not alice


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100000 random n from 1 to 50, the constraints' range, drawn once;
    # then 150 passes over all of them
    seed = [3360]
    ns = [1 + next_random(seed) % 50 for _ in range(100000)]
    trues = 0
    check = 0
    for _ in range(150):
        for n in ns:
            got = 1 if can_alice_win(n) else 0
            trues += got
            check = (check * 31 + got + n) % 1000000007
    print(f"150 passes over 100000 n: {trues} true, checksum {check}")


main()
