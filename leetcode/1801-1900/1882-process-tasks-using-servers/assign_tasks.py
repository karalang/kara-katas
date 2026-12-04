# LeetCode #1882: Process Tasks Using Servers -- the ★ arm in Python
import heapq


def assign_tasks(servers, tasks):
    free = []
    for i, w in enumerate(servers):
        heapq.heappush(free, (w, i))
    busy = []
    ans = []
    for j, t in enumerate(tasks):
        while busy and busy[0][0] <= j:
            _, w, i = heapq.heappop(busy)
            heapq.heappush(free, (w, i))
        if not free:
            at, w, i = heapq.heappop(busy)
            heapq.heappush(busy, (at + t, w, i))
            ans.append(i)
        else:
            w, i = heapq.heappop(free)
            heapq.heappush(busy, (j + t, w, i))
            ans.append(i)
    return ans


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(ans):
    return "[" + ",".join(str(x) for x in ans) + "]"


def fold(ans):
    check = len(ans)
    for i in ans:
        check = (check * 31 + i) % 1000000007
    return check


def main():
    global seed
    print(f"{show(assign_tasks([3, 3, 2], [1, 2, 3, 2, 1, 2]))} {show(assign_tasks([5, 1, 4, 3, 2], [2, 1, 2, 4, 5, 2, 1]))}")
    a = show(assign_tasks([7], [3, 1, 2]))
    b = show(assign_tasks([1, 1, 1], [5, 5, 5, 5]))
    c = show(assign_tasks([2, 1], [1, 1, 1]))
    d = show(assign_tasks([1, 2], [10, 2, 1, 1]))
    e = show(assign_tasks([2, 1], [3, 2, 1]))
    print(f"{a} {b} {c} {d} {e}")
    seed = 1882
    servers = []
    tasks = []
    for _ in range(200000):
        servers.append(1 + next_random() % 200000)
        tasks.append(1 + next_random() % 200000)
    r = fold(assign_tasks(servers, tasks))
    w = fold(assign_tasks([5] * 200000, [200000] * 200000))
    o = fold(assign_tasks([200000], tasks))
    print(f"the most: {r} {w} {o}")
    check = 0
    waits = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        m = 1 + next_random() % 12
        s = [1 + next_random() % 5 for _ in range(n)]
        t = [1 + next_random() % 6 for _ in range(m)]
        ans = assign_tasks(s, t)
        if len(ans) > n and ans[n] == ans[0]:
            waits += 1
        check = (check * 31 + fold(ans)) % 1000000007
    print(f"3000 random cases: {waits} reuse the first server next, checksum {check}")


main()
