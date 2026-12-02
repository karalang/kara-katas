# LeetCode #2678: Number of Senior Citizens -- the mirror of seniors.kara.
# The age is the two digits at places 11 and 12 of each record, read from
# their bytes, and the records with an age over 60 are counted.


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


def show(v):
    return "[" + ", ".join(v) + "]"


def record(i, age):
    phone = f"{next_random() % 100000:05}{i:05}"
    gender = "MFO"[next_random() % 3]
    return f"{phone}{gender}{age:02}{(i * 37 + 11) % 100:02}"


def main():
    fixed = [
        ["7868190130M7522", "5303914400F9211", "9273338290F4010"],
        ["1313579440F2036", "2921522980M5644"],
        ["1234567890M6012"],
        ["1234567890F6112", "0987654321O9999", "1111111111M0000"],
        ["5555555555F6060", "4444444444M6161", "3333333333O5999"],
    ]
    for details in fixed:
        print(f"{show(details)} -> {count_seniors(details)}")
    total = check = 0
    for _ in range(2000):
        n = next_random() % 100 + 1
        details = []
        for i in range(n):
            age = next_random() % 100 if next_random() % 2 == 0 else next_random() % 11 + 55
            details.append(record(i, age))
        a = count_seniors(details)
        total += a
        check = (check * 1009 + a + 1) % 1000000007
    print(f"2000 flights of 1 to 100 passengers: total {total}, checksum {check}")


main()
