# LeetCode #3386 -- mirrors button.kara: one walk over the events, each
# press's time the gap since the press before, the longest kept with its
# button, a tie going to the smaller index.


def button_with_longest_time(events):
    best_index = events[0][0]
    best_time = events[0][1]
    for i in range(1, len(events)):
        index, took = events[i][0], events[i][1] - events[i - 1][1]
        if took > best_time or (took == best_time and index < best_index):
            best_index = index
            best_time = took
    return best_index


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def events(pairs):
    return [[index, time] for index, time in pairs]


def presses(seed, n, buttons, gap):
    out = []
    time = 0
    for _ in range(n):
        time += 1 + next_random(seed) % gap
        out.append([1 + next_random(seed) % buttons, time])
    return out


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        events([(1, 2), (2, 5), (3, 9), (1, 15)]),
        events([(10, 5), (1, 7)]),
        events([(7, 4)]),
        events([(5, 3), (2, 6), (9, 9), (4, 10)]),
        events([(3, 1), (3, 4), (3, 6)]),
    ]
    print(show([button_with_longest_time(e) for e in examples]))
    seed = [3386]
    random = presses(seed, 1000, 100000, 100)
    even = [[1 + (i * 7919 + 13) % 100000, 100 * (i + 1)] for i in range(1000)]
    growing = []
    time = 0
    for i in range(1000):
        time += 1 + i // 10
        growing.append([1 + i * 104729 % 100000, time])
    print(show([button_with_longest_time(random), button_with_longest_time(even), button_with_longest_time(growing)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 20
        buttons = 1 + next_random(seed) % 10
        gap = 1 + next_random(seed) % 5
        got = button_with_longest_time(presses(seed, n, buttons, gap))
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
