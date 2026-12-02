# LeetCode #2678: Number of Senior Citizens -- benchmark. The ★ arm's
# count: the two age digits of each record read from its bytes, and the
# records over 60 counted. The same workload as seniors.kara.


def count_seniors(details):
    count = 0
    for d in details:
        b = d.encode()
        age = (b[11] - 48) * 10 + (b[12] - 48)
        if age > 60:
            count += 1
    return count


seed = 2678


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def record(i, age):
    phone = f"{next_random() % 100000:05}{i % 100000:05}"
    gender = "MFO"[next_random() % 3]
    return f"{phone}{gender}{age:02}{i % 100:02}"


def main():
    n = 200000
    details = []
    for i in range(n):
        age = next_random() % 100
        details.append(record(i, age))
    check = 0
    for p in range(200):
        for _ in range(1000):
            k = place(n)
            age = next_random() % 100
            details[k] = record(k, age)
        check = (check * 1009 + count_seniors(details) + p) % 1000000007
    print(f"200 passes over 200000 records: checksum {check}")


main()
