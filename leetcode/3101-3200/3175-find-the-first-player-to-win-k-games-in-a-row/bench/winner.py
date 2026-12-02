# Mirror of winner.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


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


def main():
    seed = [3175]
    arrays = []
    for _ in range(20):
        skills = list(range(1, 100001))
        for i in range(99999, 0, -1):
            r = next_random(seed) * 32768
            r += next_random(seed)
            j = r % (i + 1)
            skills[i], skills[j] = skills[j], skills[i]
        arrays.append(skills)
    total = 0
    check = 0
    for skills in arrays:
        for p in range(30):
            winner = find_winning_player(skills, 1 << p)
            total += winner
            check = (check * 31 + winner + 1) % 1000000007
    print(f"20 arrays of 100000 skills, 30 values of k: index sum {total}, checksum {check}")


main()
