# LeetCode #1943: Describe the Painting -- the ★ arm in Python


def split_painting(segments):
    # the change in the mixed color at each point, every start and end
    # marked as a cut, and a sweep keeping each piece with paint on it
    top = max(s[1] for s in segments)
    delta = [0] * (top + 1)
    cut = [False] * (top + 1)
    for s in segments:
        delta[s[0]] += s[2]
        delta[s[1]] -= s[2]
        cut[s[0]] = True
        cut[s[1]] = True
    painting = []
    total = 0
    start = 0
    for x in range(top + 1):
        if not cut[x]:
            continue
        if total > 0:
            painting.append([start, x, total])
        total += delta[x]
        start = x
    return painting


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def two():
    a = next_random()
    b = next_random()
    return a * 32768 + b


def draw(n, room, span, band):
    segments = []
    for i in range(n):
        start = 1 + two() % room
        end = start + 1 + two() % span
        color = i * band + 1 + two() % band
        segments.append([start, end, color])
    return segments


def fold(painting):
    check = 0
    for p in painting:
        for v in p:
            check = (check * 31 + v) % 1000000007
    return check


def show(p):
    return "[" + ", ".join("[" + ", ".join(str(v) for v in q) + "]" for q in p) + "]"


def main():
    global seed
    print(show(split_painting([[1, 4, 5], [4, 7, 7], [1, 7, 9]])))
    print(show(split_painting([[1, 7, 9], [6, 8, 15], [8, 10, 7]])))
    print(show(split_painting([[1, 4, 5], [1, 4, 7], [4, 7, 1], [4, 7, 11]])))
    print(show(split_painting([[1, 2, 1000000000]])), show(split_painting([[1, 3, 2], [5, 6, 3]])), show(split_painting([[1, 4, 5], [1, 4, 7], [4, 7, 12]])), show(split_painting([[1, 10, 1], [4, 6, 2]])))
    seed = 1943
    short = split_painting(draw(20000, 99000, 1000, 50000))
    long = split_painting(draw(20000, 50000, 50000, 50000))
    print(f"the most: {len(short)} pieces, checksum {fold(short)}; {len(long)} pieces, checksum {fold(long)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 5
        check = (check * 31 + fold(split_painting(draw(n, 10, 5, 4)))) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
