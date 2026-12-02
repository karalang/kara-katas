# LeetCode #1854: Maximum Population Year -- the bench in Python: the ★ arm
# over 3 * 10^5 calls on 1000 lists of 100 people, built once, each born
# from 1950 to 2049 and dying one to 100 years after, up to 2050, each
# call's list drawn from the checksum so far. Each call is handed the list
# itself, not a copy.


def maximum_population(logs):
    change = [0] * 101
    for born, died in logs:
        change[born - 1950] += 1
        change[died - 1950] -= 1
    alive = 0
    most = 0
    year = 1950
    for i in range(101):
        alive += change[i]
        if alive > most:
            most = alive
            year = 1950 + i
    return year


seed = 1854


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(1000):
    logs = []
    for _ in range(100):
        born = 1950 + next_random() % 100
        died = min(born + 1 + next_random() % 100, 2050)
        logs.append([born, died])
    lists.append(logs)
check = 0
for call in range(300000):
    check = (check * 31 + maximum_population(lists[(check * 7 + call) % 1000])) % 1000000007
print(f"300000 calls: checksum {check}")
