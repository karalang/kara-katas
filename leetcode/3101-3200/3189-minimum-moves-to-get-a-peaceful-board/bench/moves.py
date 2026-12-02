# Mirror of moves.kara (the ★ arm) and its bench.


# the moves along one axis: the running surplus of rooks over lines
def spread(lines, n):
    count = [0] * n
    for line in lines:
        count[line] += 1
    surplus = 0
    moves = 0
    for line in range(n):
        surplus += count[line] - 1
        moves += abs(surplus)
    return moves


def min_moves(rooks):
    n = len(rooks)
    rows = [rook[0] for rook in rooks]
    columns = [rook[1] for rook in rooks]
    return spread(rows, n) + spread(columns, n)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3189]
    boards = []
    for _ in range(200):
        taken = set()
        rooks = []
        while len(rooks) < 500:
            r = next_random(seed) * 32768
            r += next_random(seed)
            cell = r % 250000
            if cell not in taken:
                taken.add(cell)
                rooks.append([cell // 500, cell % 500])
        boards.append(rooks)
    total = 0
    check = 0
    for _ in range(200):
        for rooks in boards:
            moves = min_moves(rooks)
            total += moves
            check = (check * 31 + moves) % 1000000007
    print(f"200 boards of 500 rooks, 200 rounds: moves sum {total}, checksum {check}")


main()
