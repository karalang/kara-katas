# LeetCode #3248 -- the snake's row and column, as in snake.kara.

seed = 3248


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def final_position_of_snake(n, commands):
    row, col = 0, 0
    for command in commands:
        if command == "UP":
            row -= 1
        elif command == "DOWN":
            row += 1
        elif command == "LEFT":
            col -= 1
        else:
            col += 1
    return row * n + col


def random_walk(n, count):
    names = ["UP", "RIGHT", "DOWN", "LEFT"]
    steps = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    row, col = 0, 0
    commands = []
    while len(commands) < count:
        d = next_random() % 4
        r, c = row + steps[d][0], col + steps[d][1]
        if 0 <= r < n and 0 <= c < n:
            row, col = r, c
            commands.append(names[d])
    return commands


def main():
    print(final_position_of_snake(2, ["RIGHT", "DOWN"]))
    print(final_position_of_snake(3, ["DOWN", "RIGHT", "UP"]))
    print(final_position_of_snake(3, ["RIGHT", "RIGHT", "DOWN", "DOWN", "LEFT", "LEFT", "UP", "UP"]))
    print(final_position_of_snake(10, ["RIGHT", "DOWN"] * 9))
    total = check = 0
    for _ in range(20000):
        n = 2 + next_random() % 9
        count = 1 + next_random() % 100
        cell = final_position_of_snake(n, random_walk(n, count))
        total += cell
        check = (check * 31 + cell) % 1000000007
    print(f"20000 random walks: cell sum {total}, checksum {check}")


main()
