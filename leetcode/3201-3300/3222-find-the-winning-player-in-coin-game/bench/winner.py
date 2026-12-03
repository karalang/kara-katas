# LeetCode #3222 -- count the turns: a turn takes exactly one 75 and
# four 10s, the only way to make 115, so the game lasts min(x, y // 4)
# turns, and Alice, who moves first, wins when that count is odd. O(1)


def losing_player(x, y):
    turns = min(x, y // 4)
    return "Alice" if turns % 2 == 1 else "Bob"


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3222]
    games = []
    for _ in range(100000):
        x = 1 + next_random(seed) % 100
        y = 1 + next_random(seed) % 100
        games.append((x, y))
    alice = 0
    check = 0
    for _ in range(250):
        for x, y in games:
            name = losing_player(x, y)
            if name == "Alice":
                alice += 1
            check = (check * 31 + len(name)) % 1000000007
    print(f"100000 games, 250 rounds: Alice wins {alice}, checksum {check}")


main()
