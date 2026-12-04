# LeetCode #1496: Path Crossing -- the Python mirror of
# is_path_crossing.kara: every point the walk reaches kept in a set.


def is_path_crossing(path):
    seen = {(0, 0)}
    x = y = 0
    for step in path:
        if step == "N":
            y += 1
        elif step == "S":
            y -= 1
        elif step == "E":
            x += 1
        else:
            x -= 1
        if (x, y) in seen:
            return True
        seen.add((x, y))
    return False


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_path(n):
    return "".join("NESW"[next_random() % 4] for _ in range(n))


def b(x):
    return "true" if x else "false"


def main():
    global seed
    print(f"{b(is_path_crossing('NES'))} {b(is_path_crossing('NESWW'))}")
    print(" ".join(b(is_path_crossing(p)) for p in ["N", "NS", "NESW", "EEEEEEEEEE", "NEESSWWWNNNN", "NNEESSWWN"]))
    east = "E" * 10000
    corner = "E" * 5000 + "N" * 5000
    seed = 1496
    wander = random_path(10000)
    print(f"10000 steps: {b(is_path_crossing(east))} {b(is_path_crossing(corner))} {b(is_path_crossing(wander))}")
    check = 0
    crossed = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        path = random_path(n)
        crosses = is_path_crossing(path)
        if crosses:
            crossed += 1
        check = (check * 31 + (2 if crosses else 1)) % 1000000007
    print(f"3000 random paths: {crossed} cross, checksum {check}")


main()
