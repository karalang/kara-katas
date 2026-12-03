# LeetCode #3280 -- the bench, in Python, the same as date.kara: split
# the date at its dashes, parse each part, write each in binary with the
# `b` format spec, and join them with dashes again.


def convert_date_to_binary(date):
    parts = [f"{int(part):b}" for part in date.split("-")]
    return "-".join(parts)


def days_in(year, month):
    if month == 2:
        return 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31


def main():
    # every valid date from 1900-01-01 to 2100-12-31, the constraints'
    # range, written out before any is converted, then converted 40 times
    # over
    dates = []
    for year in range(1900, 2101):
        for month in range(1, 13):
            for day in range(1, days_in(year, month) + 1):
                dates.append(f"{year}-{month:02}-{day:02}")
    length = 0
    check = 0
    for _ in range(40):
        for date in dates:
            answer = convert_date_to_binary(date)
            length += len(answer)
            check = (check * 131 + ord(answer[-1]) + len(answer)) % 1000000007
    print(f"{len(dates)} dates, 40 rounds: answer length {length}, checksum {check}")


main()
