#!/usr/bin/env python3
# LeetCode #2534: Time Taken to Cross the Door --
# Python mirror of the star arm: event-driven two-queue
# simulation. Waiting enterers and exiters each keep their
# own queue (a list read through a head index); pref is the
# direction the door favours next -- the direction used in
# the previous second, or exit (1) after an idle second.
# When both queues are empty the clock jumps straight to
# the next arrival and pref resets to exit.


def time_taken(arrival, state):
    n = len(arrival)
    ans = [0] * n
    enter = []
    exit_ = []
    enter_head = 0
    exit_head = 0
    i = 0
    t = 0
    pref = 1
    while i < n or enter_head < len(enter) or exit_head < len(exit_):
        if enter_head >= len(enter) and exit_head >= len(exit_) \
                and i < n and arrival[i] > t:
            t = arrival[i]
            pref = 1
        while i < n and arrival[i] <= t:
            if state[i] == 0:
                enter.append(i)
            else:
                exit_.append(i)
            i += 1
        choose_enter = enter_head < len(enter) \
            and (pref == 0 or exit_head >= len(exit_))
        if choose_enter:
            ans[enter[enter_head]] = t
            enter_head += 1
            pref = 0
        else:
            ans[exit_[exit_head]] = t
            exit_head += 1
            pref = 1
        t += 1
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    arrival = []
    state = []
    t = 0
    for i in range(n):
        seed, r = next_random(seed)
        step = r % 3
        if i > 0:
            t += step
        arrival.append(t)
        seed, r = next_random(seed)
        state.append(r % 2)
    return seed, arrival, state


def show(ans):
    return ",".join(str(v) for v in ans)


def main():
    shown = [
        show(time_taken([0,1,1,2,4], [0,1,0,0,1])),
        show(time_taken([0,0,0], [1,0,1])),
        show(time_taken([0], [0])),
        show(time_taken([1], [1])),
        show(time_taken([], [])),
        show(time_taken([0,0,0], [0,0,0])),
        show(time_taken([0,0,0], [1,1,1])),
        show(time_taken([0,2,2], [0,0,1])),
        show(time_taken([0,0,1], [0,1,0])),
        show(time_taken([3,3,3], [0,1,0])),
        show(time_taken([0,1,2,3], [1,0,1,0])),
        show(time_taken([0,0,0,0], [0,1,0,0])),
        show(time_taken([0,2,2,2], [1,0,1,0])),
        show(time_taken([2,2], [0,1])),
        show(time_taken([0,0,3,3], [0,0,0,1])),
    ]
    print(" | ".join(shown))
    # the big line: every case of 1..7 persons whose arrivals
    # are non-decreasing over {0, 1, 2} (base-3 codes, the
    # decreasing ones skipped) at every state pattern
    check = 0
    total = 0
    combos = 0
    for n in range(1, 8):
        for code in range(3 ** n):
            arrival = []
            rest = code
            sorted_ok = True
            for i in range(n):
                a = rest % 3
                if i > 0 and a < arrival[i - 1]:
                    sorted_ok = False
                arrival.append(a)
                rest //= 3
            if sorted_ok:
                for mask in range(2 ** n):
                    state = []
                    bits = mask
                    for _ in range(n):
                        state.append(bits % 2)
                        bits //= 2
                    ans = time_taken(arrival, state)
                    combos += 1
                    for v in ans:
                        total += v
                        check = (check * 131 + v) % 1000000007
    print(f"big sweep: {combos} combos, {total} time in all, checksum {check}")
    seed = 2534
    check = 0
    total = 0
    for _ in range(2000):
        seed, arrival, state = random_case(seed)
        ans = time_taken(arrival, state)
        for v in ans:
            total += v
            check = (check * 131 + v) % 1000000007
    print(f"2000 random cases: {total} time in all, checksum {check}")


if __name__ == "__main__":
    main()
