#!/usr/bin/env python3
# LeetCode #1989: Maximum Number of People That Can Be Caught in
# Tag -- Python mirror of the star arm: two-pointer greedy over
# the catcher and target index queues.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def draw_team(seed, n):
    seed, r = next_random(seed)
    dist = 1 + r % 4
    team = [0] * n
    for i in range(n):
        seed, r = next_random(seed)
        team[i] = r % 2
    return seed, team, dist


def random_case(seed, max_n):
    seed, r = next_random(seed)
    n = 1 + r % max_n
    seed, r = next_random(seed)
    dist = 1 + r % n
    team = [0] * n
    for i in range(n):
        seed, r = next_random(seed)
        team[i] = r % 2
    return seed, team, dist


def main():
    shown = [
        max_people_caught_tag([0, 1, 0, 1, 0], 3),
        max_people_caught_tag([1], 1),
        max_people_caught_tag([0], 1),
        max_people_caught_tag([1, 0, 0, 1, 0], 1),
        max_people_caught_tag([1, 1, 0, 0], 1),
        max_people_caught_tag([0, 0, 0], 3),
        max_people_caught_tag([1, 0], 1),
        max_people_caught_tag([0, 1], 1),
        max_people_caught_tag([1, 0, 0], 1),
        max_people_caught_tag([0, 0, 1], 1),
        max_people_caught_tag([1, 0, 0, 0, 1], 2),
        max_people_caught_tag([0, 1, 1, 0], 1),
    ]
    print(" ".join(str(v) for v in shown))
    seed = 1989
    seed, big, big_dist = draw_team(seed, 100000)
    print(f"big array: {len(big)} elements, dist {big_dist}, {max_people_caught_tag(big, big_dist)} caught")
    check = 0
    total = 0
    for _ in range(2000):
        seed, team, dist = random_case(seed, 12)
        got = max_people_caught_tag(team, dist)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} caught, checksum {check}")


if __name__ == "__main__":
    main()
