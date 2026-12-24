#!/usr/bin/env python3
# LeetCode #2534 bench -- Python: the star arm (event-driven
# two-queue simulation, head-index queues, idle jump) on 50
# random cases from the LCG: 1..32768 persons each, arrivals
# advancing one second about every fourth person so queues
# build up and both preferences run in long stretches,
# state a coin flip from the same draw.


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


def main():
    seed = 2534
    check = 0
    for _ in range(50):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        arrival = []
        state = []
        t = 0
        for i in range(n):
            seed, r = next_random(seed)
            if i > 0 and (r // 2) % 4 == 0:
                t += 1
            arrival.append(t)
            state.append(r % 2)
        ans = time_taken(arrival, state)
        for v in ans:
            check = (check * 131 + v) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
