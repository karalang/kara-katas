# LeetCode #1986: Minimum Number of Work Sessions to Finish the Tasks -- the ★ arm in Python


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_case(n):
    tasks = [1 + next_random() % 10 for _ in range(n)]
    longest = max(tasks)
    time = longest + next_random() % (16 - longest)
    return tasks, time


def main():
    global seed
    print(f"{min_sessions([1, 2, 3], 3)} {min_sessions([3, 1, 3, 1, 1], 8)} {min_sessions([1, 2, 3, 4, 5], 15)}")
    edges = [
        min_sessions([10], 10),
        min_sessions([10] * 14, 10),
        min_sessions([7, 3, 7, 3, 6, 4], 10),
        min_sessions([4, 4, 3, 3, 2, 2], 9),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1986
    most = [min_sessions([1] * 14, 15), min_sessions([8] * 14, 15)]
    for _ in range(3):
        tasks, time = random_case(14)
        most.append(min_sessions(tasks, time))
    print(f"the most: {' '.join(str(e) for e in most)}")
    one = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        tasks, time = random_case(n)
        got = min_sessions(tasks, time)
        if got == 1:
            one += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {one} in one session, checksum {check}")


main()
