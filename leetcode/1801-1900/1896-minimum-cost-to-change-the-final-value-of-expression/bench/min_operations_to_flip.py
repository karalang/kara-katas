# LeetCode #1896: Minimum Cost to Change the Final Value of Expression -- the
# bench in Python: the same ★ algorithm and workload as
# min_operations_to_flip.kara.


def combine(v1, c1, op, v2, c2):
    if op == "&":
        if v1 == 1 and v2 == 1:
            return 1, min(c1, c2)
        if v1 == 0 and v2 == 0:
            return 0, min(c1, c2) + 1
        return 0, 1
    if v1 == 0 and v2 == 0:
        return 0, min(c1, c2)
    if v1 == 1 and v2 == 1:
        return 1, min(c1, c2) + 1
    return 1, 1


def min_operations_to_flip(expression):
    vals = [-1]
    costs = [0]
    ops = [" "]
    for b in expression:
        if b == "(":
            vals.append(-1)
            costs.append(0)
            ops.append(" ")
            continue
        if b in "&|":
            ops[-1] = b
            continue
        if b == ")":
            ops.pop()
            v, c = vals.pop(), costs.pop()
        else:
            v, c = (1 if b == "1" else 0), 1
        if vals[-1] < 0:
            vals[-1], costs[-1] = v, c
        else:
            vals[-1], costs[-1] = combine(vals[-1], costs[-1], ops[-1], v, c)
    return costs[0]


seed = 1896


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(20):
        e = []
        depth = 0
        for i in range(25000):
            if next_random() % 3 == 0:
                e.append("(")
                depth += 1
            e.append("0" if next_random() % 2 == 0 else "1")
            while depth > 0 and next_random() % 3 == 0:
                e.append(")")
                depth -= 1
            if i < 24999:
                e.append("&" if next_random() % 2 == 0 else "|")
        e.append(")" * depth)
        cases.append("".join(e))
    check = 0
    for call in range(1000):
        e = cases[(check * 7 + call) % 20]
        check = (check * 31 + min_operations_to_flip(e)) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
