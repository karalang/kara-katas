# LeetCode #1452 mirror of the star arm.
def people_indexes(favorite):
    sets = [set(lst) for lst in favorite]
    return [i for i in range(len(favorite))
            if not any(i != j and sets[i] <= sets[j] for j in range(len(favorite)))]

def drawn_people(n, pool, nxt):
    people = []
    for _ in range(n):
        size = 1 + nxt() % 8
        lst = []
        for _ in range(size):
            name = f"c{nxt() % pool}"
            if name not in lst:
                lst.append(name)
        people.append(lst)
    return people

def main():
    shown = [people_indexes([["leetcode","google","facebook"],["google","microsoft"],["google","facebook"],["google"],["amazon"]]),
             people_indexes([["leetcode","google","facebook"],["leetcode","amazon"],["facebook","google"]]),
             people_indexes([["leetcode"],["google"],["facebook"],["amazon"]]),
             people_indexes([["a"],["a"]])]
    print(" | ".join(",".join(str(k) for k in s) for s in shown))
    seed = 1452
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    big = drawn_people(2000, 12, nxt)
    print("2000 people: " + ",".join(str(k) for k in people_indexes(big)))
    check = total = 0
    for _ in range(2000):
        n = 1 + nxt() % 12
        got = people_indexes(drawn_people(n, 6, nxt))
        total += len(got)
        for idx in got:
            check = (check * 131 + idx + 1) % 1000000007
        check = (check * 131 + 7) % 1000000007
    print(f"2000 random cases: {total} indices in all, checksum {check}")

if __name__ == "__main__":
    main()
