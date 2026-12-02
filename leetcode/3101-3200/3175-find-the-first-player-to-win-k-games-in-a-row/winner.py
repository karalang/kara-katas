# Mirror of winner.kara (the ★ arm) and its harness.


def find_winning_player(skills, k):
    front = 0
    wins = 0
    for i in range(1, len(skills)):
        if skills[i] > skills[front]:
            front = i
            wins = 1
        else:
            wins += 1
        if wins == k:
            return front
    return front


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def draw(n, seed):
    skills = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        r = next_random(seed) * 32768
        r += next_random(seed)
        j = r % (i + 1)
        skills[i], skills[j] = skills[j], skills[i]
    return [7 * v + 3 for v in skills]


def main():
    rising = list(range(1, 11))
    examples = [
        ([4, 2, 6, 3, 9], 2),
        ([2, 5, 4], 3),
        ([1, 5], 1),
        ([3, 1, 2, 4], 2),
        (rising, 1000000000),
    ]
    answers = [find_winning_player(s, k) for s, k in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    n = 100000
    seed = [3175]
    up = list(range(1, n + 1))
    down = list(range(n, 0, -1))
    mixed = draw(n, seed)
    print(f"{find_winning_player(up, 1000000000)} {find_winning_player(down, 1)} {find_winning_player(mixed, 40)}")
    total = 0
    check = 0
    for _ in range(20000):
        size = 2 + next_random(seed) % 39
        skills = draw(size, seed)
        k = 1 + next_random(seed) % 45
        winner = find_winning_player(skills, k)
        total += winner
        check = (check * 31 + winner + 1) % 1000000007
    print(f"20000 random arrays: index sum {total}, checksum {check}")


main()
