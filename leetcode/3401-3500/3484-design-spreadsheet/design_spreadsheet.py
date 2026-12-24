#!/usr/bin/env python3
# LeetCode #3484: Design Spreadsheet -- Python mirror
# of the star arm: a sparse dict keyed by cell name,
# holding only the cells that have been set. An unset
# cell is absent and reads as 0, reset_cell pops the
# entry (so resetting an unset cell is a no-op), and
# get_value splits the formula body on "+" and
# evaluates each operand: a leading capital letter is
# a cell reference, anything else a nonnegative
# constant. The rows bound is kept for API parity but
# never consulted.


class Spreadsheet:
    def __init__(self, rows):
        self.cells = {}
        self.rows = rows

    def set_cell(self, cell, value):
        self.cells[cell] = value

    def reset_cell(self, cell):
        self.cells.pop(cell, None)

    def operand(self, part):
        if "A" <= part[0] <= "Z":
            return self.cells.get(part, 0)
        return int(part)

    def get_value(self, formula):
        total = 0
        for part in formula[1:].split("+"):
            total += self.operand(part)
        return total


# ---- test harness ---------------------------------------------------------
# Same encoding as the Kara harness: ops
# (kind, x1, x2, x3, y1, y2, y3), kind 0 set, 1 reset,
# 2 get with operands (x1, x2, x3) and (y1, y2, y3),
# each a cell when its first field is 0 and a constant
# when it is 1; every get_value result folds into the
# checksum by (check * 131 + got) % 1000000007.


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def cell_name(col, row):
    return chr(65 + col) + str(row)


def operand_name(kind, a, b):
    if kind == 0:
        return cell_name(a, b)
    return str(a)


def drive(ops, rows, check):
    sheet = Spreadsheet(rows)
    for kind, x1, x2, x3, y1, y2, y3 in ops:
        if kind == 0:
            sheet.set_cell(cell_name(x1, x2), x3)
        elif kind == 1:
            sheet.reset_cell(cell_name(x1, x2))
        else:
            formula = ("=" + operand_name(x1, x2, x3)
                       + "+" + operand_name(y1, y2, y3))
            check = fold(check, sheet.get_value(formula))
    return check


def random_ops(seed, rows):
    ops = []
    for _ in range(50):
        seed, rk = next_random(seed)
        seed, ra = next_random(seed)
        seed, rb = next_random(seed)
        seed, rc = next_random(seed)
        seed, rd = next_random(seed)
        seed, re = next_random(seed)
        seed, rf = next_random(seed)
        if rk % 3 == 0:
            ops.append((0, ra % 26, 1 + rb % rows,
                        rc % 100001, 0, 0, 0))
        elif rk % 3 == 1:
            ops.append((1, ra % 26, 1 + rb % rows,
                        0, 0, 0, 0))
        else:
            if ra % 2 == 0:
                x = (0, rb % 26, 1 + rc % rows)
            else:
                x = (1, rb % 100001, 0)
            if rd % 2 == 0:
                y = (0, re % 26, 1 + rf % rows)
            else:
                y = (1, re % 100001, 0)
            ops.append((2,) + x + y)
    return seed, ops


def big_ops():
    ops = []
    for i in range(10000):
        if i % 7 < 4:
            ops.append((0, (i * 7) % 26, 1 + (i * 37) % 50,
                        (i * 12345) % 100001, 0, 0, 0))
        elif i % 7 == 4:
            ops.append((1, (i * 11) % 26, 1 + (i * 53) % 50,
                        0, 0, 0, 0))
        elif i % 2 == 0:
            ops.append((2, 0, (i * 7) % 26,
                        1 + (i * 37) % 50,
                        1, (i * 97) % 100001, 0))
        else:
            ops.append((2, 0, (i * 7) % 26,
                        1 + (i * 37) % 50,
                        0, (i * 13) % 26, 1 + (i * 29) % 50))
    return ops


def main():
    parts = []
    sheet = Spreadsheet(3)
    parts.append(str(sheet.get_value("=5+7")))
    sheet.set_cell("A1", 10)
    parts.append(str(sheet.get_value("=A1+6")))
    sheet.set_cell("B2", 15)
    parts.append(str(sheet.get_value("=A1+B2")))
    sheet.reset_cell("A1")
    parts.append(str(sheet.get_value("=A1+B2")))
    sheet = Spreadsheet(3)
    parts.append(str(sheet.get_value("=C3+D3")))
    parts.append(str(sheet.get_value("=0+0")))
    parts.append(str(sheet.get_value("=100000+100000")))
    sheet.set_cell("C3", 100000)
    parts.append(str(sheet.get_value("=C3+C3")))
    sheet.set_cell("C3", 7)
    parts.append(str(sheet.get_value("=C3+0")))
    sheet.reset_cell("C3")
    parts.append(str(sheet.get_value("=0+C3")))
    sheet.reset_cell("C3")
    parts.append(str(sheet.get_value("=C3+5")))
    sheet.set_cell("A3", 1)
    parts.append(str(sheet.get_value("=A3+A3")))
    sheet = Spreadsheet(1000)
    sheet.set_cell("Z1000", 99999)
    parts.append(str(sheet.get_value("=Z1000+1")))
    parts.append(str(sheet.get_value("=A1000+Z1000")))
    sheet.set_cell("A1", 100000)
    parts.append(str(sheet.get_value("=A1+Z1000")))
    sheet.reset_cell("Z1000")
    parts.append(str(sheet.get_value("=Z1000+Z1000")))
    sheet = Spreadsheet(1)
    parts.append(str(sheet.get_value("=Z1+A1")))
    sheet.set_cell("Z1", 3)
    parts.append(str(sheet.get_value("=3+Z1")))
    parts.append(str(sheet.get_value("=Z1+3")))
    print(" ".join(parts))
    check = drive(big_ops(), 1000, 0)
    print(f"big: 10000 ops, checksum {check}")
    seed = 3484
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        rows = 1 + r % 50
        seed, ops = random_ops(seed, rows)
        check = drive(ops, rows, check)
    print(f"200 random sequences: checksum {check}")


if __name__ == "__main__":
    main()
