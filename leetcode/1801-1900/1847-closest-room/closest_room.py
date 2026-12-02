# LeetCode #1847: Closest Room -- the ★ arm in Python, with a sorted list
# and bisect as the set of open room ids
from bisect import bisect_left, bisect_right, insort


def closest_room(rooms, queries):
    by_size = sorted(range(len(rooms)), key=lambda r: -rooms[r][1])
    asked = sorted(range(len(queries)), key=lambda q: -queries[q][1])
    open_ids = []
    answer = [-1] * len(queries)
    nxt = 0
    for q in asked:
        preferred, least = queries[q]
        while nxt < len(by_size) and rooms[by_size[nxt]][1] >= least:
            insort(open_ids, rooms[by_size[nxt]][0])
            nxt += 1
        i = bisect_right(open_ids, preferred)
        below = open_ids[i - 1] if i > 0 else None
        j = bisect_left(open_ids, preferred)
        above = open_ids[j] if j < len(open_ids) else None
        if below is not None and above is not None:
            answer[q] = above if above - preferred < preferred - below else below
        elif below is not None:
            answer[q] = below
        elif above is not None:
            answer[q] = above
    return answer


seed = 1847


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def fold(answer):
    check = 0
    for a in answer:
        check = (check * 31 + a + 1) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(show(closest_room([[2, 2], [1, 2], [3, 2]], [[3, 1], [3, 3], [5, 2]])))
    print(show(closest_room([[1, 4], [2, 3], [3, 5], [4, 1], [5, 2]], [[2, 3], [2, 4], [2, 5]])))
    print(" ".join(show(x) for x in [closest_room([[7, 5]], [[7, 5], [7, 6]]), closest_room([[2, 1], [6, 1]], [[4, 1]]), closest_room([[3, 2], [5, 2]], [[100, 1], [1, 1]]), closest_room([[4, 1], [9, 8]], [[5, 2]]), closest_room([[1, 10000000], [10000000, 1]], [[5000000, 1], [10000000, 10000000]])]))
    ids = []
    for i in range(100000):
        ids.append(i * 97 + 1 + next_random() % 97)
    for i in range(99999, 0, -1):
        j = wide_random() % (i + 1)
        ids[i], ids[j] = ids[j], ids[i]
    wide = []
    narrow = []
    for id_ in ids:
        wide.append([id_, 1 + wide_random() % 10000000])
        narrow.append([id_, 1 + next_random() % 100])
    wide_asks = []
    narrow_asks = []
    for _ in range(10000):
        a = 1 + wide_random() % 10000000
        b = 1 + wide_random() % 10000000
        wide_asks.append([a, b])
        a = 1 + wide_random() % 10000000
        b = 1 + next_random() % 101
        narrow_asks.append([a, b])
    print(f"the most: {fold(closest_room(wide, wide_asks))} {fold(closest_room(narrow, narrow_asks))}")
    check = 0
    for _ in range(3000):
        span = 1 + next_random() % 30
        rooms = []
        for id_ in range(1, span + 1):
            if next_random() % 3 == 0:
                rooms.append([id_, 1 + next_random() % 10])
        if not rooms:
            rooms.append([span, 1 + next_random() % 10])
        asks = []
        for _ in range(1 + next_random() % 8):
            a = 1 + next_random() % 31
            b = 1 + next_random() % 11
            asks.append([a, b])
        check = (check * 31 + fold(closest_room(rooms, asks))) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
