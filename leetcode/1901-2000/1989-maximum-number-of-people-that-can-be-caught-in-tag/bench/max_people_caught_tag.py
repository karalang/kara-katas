#!/usr/bin/env python3
# LeetCode #1989 bench -- Python: the star arm (two-pointer greedy
# over the catcher and target index queues) on 100 rounds of 50000-element random teams from the LCG (each person 0 or 1, dist 1 to 4 drawn first each round).


def max_people_caught_tag(team, dist):
    catchers = []
    targets = []
    for i in range(len(team)):
        if team[i] == 1:
            catchers.append(i)
        else:
            targets.append(i)
    i = 0
    j = 0
    caught = 0
    while i < len(catchers) and j < len(targets):
        if targets[j] < catchers[i] - dist:
            j += 1
        elif targets[j] <= catchers[i] + dist:
            caught += 1
            i += 1
            j += 1
        else:
            i += 1
    return caught


def bench_case(seed, n):
    seed = (seed * 1103515245 + 12345) % 2147483648
    dist = 1 + (seed // 65536) % 4
    team = [0] * n
    for i in range(n):
        seed = (seed * 1103515245 + 12345) % 2147483648
        team[i] = (seed // 65536) % 2
    return seed, team, dist


def main():
    seed = 1989
    check = 0
    for _ in range(100):
        seed, team, dist = bench_case(seed, 50000)
        got = max_people_caught_tag(team, dist)
        check = (check * 131 + got) % 1000000007
    print(f"100 rounds of 50000 random teams: checksum {check}")


if __name__ == "__main__":
    main()
