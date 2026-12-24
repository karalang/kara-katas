#!/usr/bin/env python3
# LeetCode #2408: Design SQL -- Python mirror of the star arm:
# a map from each table name to its rows, with a second map for
# the column counts. A row's id is its index plus one, so no
# counter is stored: a failed insert appends nothing and
# consumes no id, and a removal replaces the row with an empty
# tombstone, keeping later ids and the freed id unreused.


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


def run(names, columns, ops):
    sql = Sql(names, columns)
    answers = []
    for kind, name, row, row_id, column_id in ops:
        if kind == 0:
            answers.append("true" if sql.ins(name, row) else "false")
        elif kind == 1:
            sql.rmv(name, row_id)
            answers.append("null")
        elif kind == 2:
            answers.append(sql.sel(name, row_id, column_id))
        else:
            answers.append("[" + ";".join(sql.exp(name)) + "]")
    return answers


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def tally(answers, check):
    for answer in answers:
        for c in answer:
            check = (check * 131 + ord(c)) % 1000000007
        check = (check * 131 + 1) % 1000000007
    return check


def random_case(seed):
    pool = ["a", "bb", "ccc", "dddd"]
    seed, r = next_random(seed)
    ntab = 1 + r % 4
    names = []
    columns = []
    for i in range(ntab):
        names.append(pool[i])
        seed, r = next_random(seed)
        columns.append(1 + r % 3)
    ops = []
    seed, r = next_random(seed)
    count = 1 + r % 40
    for _ in range(count):
        seed, r = next_random(seed)
        kind = r % 4
        seed, r = next_random(seed)
        table = r % (ntab + 1)
        name = "zz" if table == ntab else pool[table]
        seed, r = next_random(seed)
        width = 1 + r % 4
        row = []
        for _ in range(width):
            seed, r = next_random(seed)
            row.append(chr(97 + r % 26))
        seed, r = next_random(seed)
        row_id = r % 7
        seed, r = next_random(seed)
        column_id = r % 5
        ops.append((kind, name, row, row_id, column_id))
    return seed, names, columns, ops


def main():
    print(" ".join(run(["one", "two", "three"], [2, 3, 1], [
        (0, "two", ["first", "second", "third"], 0, 0),
        (2, "two", [], 1, 3),
        (0, "two", ["fourth", "fifth", "sixth"], 0, 0),
        (3, "two", [], 0, 0),
        (1, "two", [], 1, 0),
        (2, "two", [], 2, 2),
        (3, "two", [], 0, 0),
    ])))
    print(" ".join(run(["one", "two", "three"], [2, 3, 1], [
        (0, "two", ["first", "second", "third"], 0, 0),
        (2, "two", [], 1, 3),
        (1, "two", [], 1, 0),
        (2, "two", [], 1, 2),
        (0, "two", ["fourth", "fifth"], 0, 0),
        (0, "two", ["fourth", "fifth", "sixth"], 0, 0),
    ])))
    print(" ".join(run(["one", "two", "three"], [2, 3, 1], [
        (0, "zz", ["a", "b"], 0, 0),
        (0, "one", ["a"], 0, 0),
        (0, "one", ["a", "b"], 0, 0),
        (1, "one", [], 1, 0),
        (0, "one", ["c", "d"], 0, 0),
        (2, "one", [], 1, 1),
        (2, "one", [], 2, 3),
        (2, "one", [], 2, 0),
        (2, "zz", [], 1, 1),
        (3, "one", [], 0, 0),
        (3, "zz", [], 0, 0),
        (3, "three", [], 0, 0),
        (1, "zz", [], 1, 0),
        (1, "one", [], 99, 0),
        (3, "one", [], 0, 0),
    ])))
    print(" ".join(run(["a", "b"], [1, 2], [
        (0, "a", ["x"], 0, 0),
        (0, "b", ["p", "q"], 0, 0),
        (0, "a", ["y"], 0, 0),
        (3, "a", [], 0, 0),
        (3, "b", [], 0, 0),
        (1, "a", [], 1, 0),
        (1, "a", [], 1, 0),
        (2, "a", [], 2, 1),
        (0, "b", ["r", "s"], 0, 0),
        (3, "b", [], 0, 0),
    ])))
    alphabet = [
        (0, "t", ["a", "b"], 0, 0),
        (0, "t", ["c"], 0, 0),
        (0, "u", ["d"], 0, 0),
        (1, "t", [], 1, 0),
        (2, "t", [], 1, 2),
        (3, "t", [], 0, 0),
    ]
    check = 0
    total = 0
    combos = 0
    for length in range(6):
        for code in range(6 ** length):
            ops = []
            rest = code
            for _ in range(length):
                ops.append(alphabet[rest % 6])
                rest //= 6
            answers = run(["t", "u"], [2, 1], ops)
            total += len(answers)
            combos += 1
            check = tally(answers, check)
    print(f"big sweep: {combos} combos, {total} answers in all, checksum {check}")
    seed = 2408
    check = 0
    total = 0
    for _ in range(2000):
        seed, names, columns, ops = random_case(seed)
        answers = run(names, columns, ops)
        total += len(answers)
        check = tally(answers, check)
    print(f"2000 random cases: {total} answers in all, checksum {check}")


if __name__ == "__main__":
    main()
