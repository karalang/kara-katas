# LeetCode #1986 bench: ten sets of 14 tasks from 1 to 10, each with a
# session from the longest task to 15, drawn once; then 200 calls of
# the ★ arm, each on the set the checksum so far picks.


def min_sessions(tasks, session_time):
    # over every set of tasks done, as a bit mask, the fewest sessions and
    # then the least time used in the last of them, which is all the next
    # task needs to know: it joins the last session if it fits, and opens
    # a new one if not
    n = len(tasks)
    full = 1 << n
    big = 1 << 63
    sessions = [big] * full
    used = [0] * full
    sessions[0] = 1
    for mask in range(full):
        if sessions[mask] == big:
            continue
        for i in range(n):
            if (mask >> i) & 1:
                continue
            nxt = mask | (1 << i)
            if used[mask] + tasks[i] <= session_time:
                s, u = sessions[mask], used[mask] + tasks[i]
            else:
                s, u = sessions[mask] + 1, tasks[i]
            if s < sessions[nxt] or (s == sessions[nxt] and u < used[nxt]):
                sessions[nxt] = s
                used[nxt] = u
    return sessions[full - 1]


seed = 1986


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


sets = []
times = []
for _ in range(10):
    tasks = [1 + next_random() % 10 for _ in range(14)]
    longest = max(tasks)
    times.append(longest + next_random() % (16 - longest))
    sets.append(tasks)
check = 0
for _ in range(200):
    k = check % 10
    check = (check * 31 + min_sessions(sets[k], times[k])) % 1000000007
print(f"200 calls: checksum {check}")
