# LeetCode #3360 -- the ★ arm in Python: the game played out. Alice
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # LeetCode's two examples and four more: 10, just enough for Alice's
    # first turn; 19, enough for Bob's too; 27, enough for Alice's
    # second; and 50, the constraints' most
    examples = [12, 1, 10, 19, 27, 50]
    print("[" + ", ".join("true" if can_alice_win(n) else "false" for n in examples) + "]")
    # every n from 1 to 50: the ones where Alice wins
    wins = [n for n in range(1, 51) if can_alice_win(n)]
    print(f"Alice wins at {len(wins)} of 50: {wins}")
    # 2000 random n from 1 to 50
    trues = 0
    check = 0
    seed = [3360]
    for _ in range(2000):
        n = 1 + next_random(seed) % 50
        got = 1 if can_alice_win(n) else 0
        trues += got
        check = (check * 31 + got + n) % 1000000007
    print(f"2000 random n: {trues} true, checksum {check}")


main()
