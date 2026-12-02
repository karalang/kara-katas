# LeetCode #1942: The Number of the Smallest Unoccupied Chair -- the bench in Python
import heapq


def smallest_chair(times, target_friend):
    # the friends taken in order of arrival, the free chairs in one heap
    # and the taken ones in another by when they come free
    order = sorted(range(len(times)), key=lambda i: times[i][0])
    free = []
    taken = []
    next_chair = 0
    for f in order:
        arrive = times[f][0]
        while taken and taken[0][0] <= arrive:
            leave, chair = heapq.heappop(taken)
            heapq.heappush(free, chair)
        if free:
            chair = heapq.heappop(free)
        else:
            chair = next_chair
            next_chair += 1
        if f == target_friend:
            return chair
        heapq.heappush(taken, (times[f][1], chair))
    return -1


seed = 1942


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def two():
    a = next_random()
    b = next_random()
    return a * 32768 + b


parties = []
for _ in range(10):
    at = list(range(1, 100001))
    for i in range(len(at) - 1, 0, -1):
        j = two() % (i + 1)
        at[i], at[j] = at[j], at[i]
    times = []
    for i in range(10000):
        leave = min(at[i] + 1 + two() % 20000, 100000)
        times.append([at[i], leave])
    parties.append(times)
check = 0
for _ in range(300):
    chair = smallest_chair(parties[check % 10], check % 10000)
    check = (check * 31 + chair + 1) % 1000000007
print(f"300 calls: checksum {check}")
