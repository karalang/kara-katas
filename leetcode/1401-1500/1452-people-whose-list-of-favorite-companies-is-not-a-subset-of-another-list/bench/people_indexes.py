# LeetCode #1452 bench -- Python: set + issubset, same workload.
def people_indexes(favorite):
    sets = [set(lst) for lst in favorite]
    return [i for i in range(len(favorite))
            if not any(i != j and sets[i] <= sets[j] for j in range(len(favorite)))]

seed = 1452
def nxt():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536

check = 0
for _ in range(50):
    people = []
    for _ in range(1000):
        size = 1 + nxt() % 8
        lst = []
        for _ in range(size):
            name = f"c{nxt() % 100}"
            if name not in lst:
                lst.append(name)
        people.append(lst)
    for idx in people_indexes(people):
        check = (check * 131 + idx + 1) % 1000000007
    check = (check * 131 + 7) % 1000000007
print(f"50 rounds of 1000 people: checksum {check}")
