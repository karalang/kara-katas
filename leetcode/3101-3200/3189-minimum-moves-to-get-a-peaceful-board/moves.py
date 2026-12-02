# Mirror of moves.kara (the ★ arm) and its harness.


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


# n rooks on distinct cells of an n by n board, a cell drawn again
# while it is taken
def draw_board(n, seed):
    taken = set()
    rooks = []
    while len(rooks) < n:
        r = next_random(seed) * 32768
        r += next_random(seed)
        cell = r % (n * n)
        if cell not in taken:
            taken.add(cell)
            rooks.append([cell // n, cell % n])
    return rooks


def main():
    examples = [
        [[0, 0], [1, 0], [1, 1]],
        [[0, 0], [0, 1], [0, 2], [0, 3]],
        [[0, 0]],
        [[0, 0], [1, 0], [2, 0]],
        [[3, 1], [0, 3], [2, 0], [1, 2]],
    ]
    print("[" + ", ".join(str(min_moves(rooks)) for rooks in examples) + "]")
    seed = [3189]
    total = 0
    check = 0
    for _ in range(40):
        moves = min_moves(draw_board(500, seed))
        total += moves
        check = (check * 31 + moves) % 1000000007
    print(f"40 boards of 500 rooks: moves sum {total}, checksum {check}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 9
        moves = min_moves(draw_board(n, seed))
        total += moves
        check = (check * 31 + moves) % 1000000007
    print(f"3000 random boards: moves sum {total}, checksum {check}")


main()
