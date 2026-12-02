# LeetCode #1943: Describe the Painting -- the bench in Python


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


seed = 1943


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def two():
    a = next_random()
    b = next_random()
    return a * 32768 + b


paintings = []
for _ in range(10):
    segments = []
    for i in range(20000):
        start = 1 + two() % 95000
        end = start + 1 + two() % 5000
        color = i * 50000 + 1 + two() % 50000
        segments.append([start, end, color])
    paintings.append(segments)
check = 0
for _ in range(200):
    for p in split_painting(paintings[check % 10]):
        check = (check * 31 + p[0] + p[1] + p[2]) % 1000000007
print(f"200 calls: checksum {check}")
