# LeetCode #3386 -- mirrors bench/button.kara: one walk over the events, each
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



# ---- the bench --------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 1000 events, the constraints' most, buttons up to 10^5 and gaps of 1
    # to 100, drawn once; then 60000 rounds, the r-th giving one press a
    # new button and a new time between its neighbours, and answering
    seed = [3386]
    n = 1000
    events = []
    time = 0
    for _ in range(n):
        time += 1 + next_random(seed) % 100
        events.append([1 + next_random(seed) % 100000, time])
    total = 0
    check = 0
    for r in range(60000):
        i = 1 + r * 7919 % (n - 2)
        events[i][0] = 1 + next_random(seed) % 100000
        low, high = events[i - 1][1], events[i + 1][1]
        if high - low > 1:
            events[i][1] = low + 1 + next_random(seed) % (high - low - 1)
        got = button_with_longest_time(events)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"60000 rounds over 1000 events: sum {total}, checksum {check}")


main()
