# LeetCode #1942: The Number of the Smallest Unoccupied Chair -- the ★ arm in Python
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def two():
    a = next_random()
    b = next_random()
    return a * 32768 + b


def draw(n, top, stay, limit):
    at = list(range(1, top + 1))
    for i in range(len(at) - 1, 0, -1):
        j = two() % (i + 1)
        at[i], at[j] = at[j], at[i]
    times = []
    for i in range(n):
        leave = min(at[i] + 1 + two() % stay, limit)
        times.append([at[i], leave])
    return times


def main():
    global seed
    print(smallest_chair([[1, 4], [2, 3], [4, 6]], 1), smallest_chair([[3, 10], [1, 5], [2, 6]], 0))
    print(smallest_chair([[1, 2], [2, 3]], 1), smallest_chair([[1, 3], [2, 4]], 1), smallest_chair([[5, 6], [1, 10]], 0), smallest_chair([[1, 10], [2, 3], [3, 4]], 2), smallest_chair([[1, 100], [2, 3], [4, 5], [6, 7]], 3))
    seed = 1942
    many = draw(10000, 100000, 20000, 100000)
    crowd = [[i + 1, 100000] for i in range(10000)]
    print(f"the most: {smallest_chair(many, 0)} {smallest_chair(many, 5000)} {smallest_chair(many, 9999)} {smallest_chair(crowd, 9999)}")
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 7
        times = draw(n, 20, 10, 100000)
        target = next_random() % n
        check = (check * 31 + smallest_chair(times, target) + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
