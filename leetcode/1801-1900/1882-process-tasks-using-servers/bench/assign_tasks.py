# LeetCode #1882: Process Tasks Using Servers -- the bench in Python: the
# same ★ algorithm and workload as assign_tasks.kara.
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


seed = 1882


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(50):
        servers = [1 + next_random() % 100000 for _ in range(1000)]
        tasks = [1 + next_random() % 2000 for _ in range(10000)]
        cases.append((servers, tasks))
    check = 0
    for call in range(1000):
        servers, tasks = cases[(check * 7 + call) % 50]
        for i in assign_tasks(servers, tasks):
            check = (check * 31 + i) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
