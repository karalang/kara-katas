# LeetCode #1496: Path Crossing -- the bench in Python, mirroring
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


def main():
    seed = 1496
    steps = []
    for _ in range(10000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        steps.append("N" if seed // 65536 % 2 == 0 else "E")
    check = 0
    for call in range(1000):
        at = (check + call * 7919) % 10000
        kept = steps[at]
        steps[at] = "S" if call % 2 == 0 else "W"
        path = "".join(steps)
        check = (check * 31 + (2 if is_path_crossing(path) else 1) + at) % 1000000007
        steps[at] = kept
    print(f"1000 calls over 10000 steps: checksum {check}")


main()
