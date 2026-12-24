#!/usr/bin/env python3
# LeetCode #3484 bench -- Python: the star arm (sparse
# dict keyed by cell name) on one sheet of 1000 rows
# driven through 500000 calls generated from the LCG,
# three draws per call: the kind is set 5/10, reset
# 2/10, get 3/10; the cell is a uniform column and a
# row in 1..1000; a set stores (ra * 3 + rb) % 100001;
# a get builds a formula naming that cell plus,
# alternating by the kind draw, a constant
# (ra + rb) % 100001 or the transposed cell. Every
# get_value result folds into the checksum by
# (check * 131 + got) % 1000000007. Cell names and
# formula strings are built inside the timed region
# for every implementation, and every implementation
# parses them back. The LCG is inlined in main; the
# draws are the same as the other mirrors.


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


def fold(check, got):
    return (check * 131 + got) % 1000000007


def cell_name(col, row):
    return chr(65 + col) + str(row)


def main():
    seed = 3484
    check = 0
    sheet = Spreadsheet(1000)
    for _ in range(500000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        rk = seed // 65536
        seed = (seed * 1103515245 + 12345) % 2147483648
        ra = seed // 65536
        seed = (seed * 1103515245 + 12345) % 2147483648
        rb = seed // 65536
        cell = cell_name(ra % 26, 1 + rb % 1000)
        if rk % 10 < 5:
            sheet.set_cell(cell, (ra * 3 + rb) % 100001)
        elif rk % 10 < 7:
            sheet.reset_cell(cell)
        else:
            if rk % 2 == 0:
                formula = "=" + cell + "+" + \
                    str((ra + rb) % 100001)
            else:
                formula = "=" + cell + "+" + \
                    cell_name(rb % 26, 1 + ra % 1000)
            check = fold(check, sheet.get_value(formula))
    print(f"500000 ops: checksum {check}")


if __name__ == "__main__":
    main()
