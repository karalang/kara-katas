# LeetCode #3280 -- mirror of date.kara: split the date at its dashes,
# parse each part, write each in binary with no leading zeros, and join
# them with dashes again.


def convert_date_to_binary(date):
    return "-".join(f"{int(part):b}" for part in date.split("-"))


def days_in(year, month):
    if month == 2:
        return 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31


def main():
    for date in ["2080-02-29", "1900-01-01", "2100-12-31", "2048-08-16"]:
        print(f"{date} -> {convert_date_to_binary(date)}")
    dates = 0
    length = 0
    check = 0
    for year in range(1900, 2101):
        for month in range(1, 13):
            for day in range(1, days_in(year, month) + 1):
                answer = convert_date_to_binary(f"{year}-{month:02}-{day:02}")
                dates += 1
                length += len(answer)
                for b in answer.encode():
                    check = (check * 131 + b) % 1000000007
    print(f"{dates} dates: answer length {length}, checksum {check}")


main()
