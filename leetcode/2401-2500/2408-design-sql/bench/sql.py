#!/usr/bin/env python3
# LeetCode #2408 bench -- Python: the star arm (dict from table
# name to its rows, empty tombstones for removals) on 200
# cases of 400 operations from the LCG: eight tables a..h with
# 1..3 columns, each operation drawing kind, table (one past
# the last is the unknown "zz"), row width and one-letter
# cells, row id 0..15 and column id 0..4, in that order.


class Sql:
    def __init__(self, names, columns):
        self.tables = {name: [] for name in names}
        self.columns = dict(zip(names, columns))

    def ins(self, name, row):
        if name not in self.columns or len(row) != self.columns[name]:
            return False
        self.tables[name].append(list(row))
        return True

    def rmv(self, name, row_id):
        if name in self.tables and 1 <= row_id <= len(self.tables[name]):
            self.tables[name][row_id - 1] = []

    def sel(self, name, row_id, column_id):
        if name not in self.tables:
            return "<null>"
        if row_id < 1 or row_id > len(self.tables[name]):
            return "<null>"
        row = self.tables[name][row_id - 1]
        if column_id < 1 or column_id > len(row):
            return "<null>"
        return row[column_id - 1]

    def exp(self, name):
        if name not in self.tables:
            return []
        return [
            ",".join([str(i + 1)] + row)
            for i, row in enumerate(self.tables[name])
            if row
        ]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def tally(answer, check):
    for c in answer:
        check = (check * 131 + ord(c)) % 1000000007
    return (check * 131 + 1) % 1000000007


def main():
    names = ["a", "b", "c", "d", "e", "f", "g", "h"]
    columns = [1, 2, 3, 1, 2, 3, 1, 2]
    seed = 2408
    check = 0
    for _case in range(200):
        sql = Sql(names, columns)
        for _op in range(400):
            seed, r = next_random(seed)
            kind = r % 4
            seed, r = next_random(seed)
            table = r % 9
            name = "zz" if table == 8 else names[table]
            seed, r = next_random(seed)
            width = 1 + r % 4
            row = []
            for _ in range(width):
                seed, r = next_random(seed)
                row.append(chr(97 + r % 26))
            seed, r = next_random(seed)
            row_id = r % 16
            seed, r = next_random(seed)
            column_id = r % 5
            if kind == 0:
                answer = "true" if sql.ins(name, row) else "false"
            elif kind == 1:
                sql.rmv(name, row_id)
                answer = "null"
            elif kind == 2:
                answer = sql.sel(name, row_id, column_id)
            else:
                answer = "[" + ";".join(sql.exp(name)) + "]"
            check = tally(answer, check)
    print(f"200 cases of 400 operations: checksum {check}")


if __name__ == "__main__":
    main()
