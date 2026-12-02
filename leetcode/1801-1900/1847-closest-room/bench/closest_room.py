# LeetCode #1847: Closest Room -- the bench in Python: the ★ arm, a sorted
# list and bisect as the set of open ids, over 30 calls, each on the first
# 50000 to 99999 of one list of 10^5 rooms, with ids up to 10^7 given out
# of order and sizes up to 10^7, and on 10^4 queries from one list of
# 10^5, both built once, each call's rooms and the place of its queries
# drawn from the checksum so far. Each call is handed its own copy of its
# rooms and queries.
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


def main():
    ids = [i * 97 + 1 + next_random() % 97 for i in range(100000)]
    for i in range(99999, 0, -1):
        j = wide_random() % (i + 1)
        ids[i], ids[j] = ids[j], ids[i]
    rooms = [[id_, 1 + wide_random() % 10000000] for id_ in ids]
    queries = []
    for _ in range(100000):
        a = 1 + wide_random() % 10000000
        b = 1 + wide_random() % 10000000
        queries.append([a, b])
    check = 0
    for call in range(30):
        n = 50000 + (check + call) % 50000
        start = (check * 7 + call) % 90000
        answer = closest_room([r[:] for r in rooms[:n]], [q[:] for q in queries[start:start + 10000]])
        for a in answer:
            check = (check * 31 + a + 1) % 1000000007
    print(f"30 calls: checksum {check}")


main()
