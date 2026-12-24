// LeetCode #3484 bench -- C: one sheet of 1000 rows
// driven through 500000 calls generated from the
// LCG, three draws per call: the kind is set 5/10,
// reset 2/10, get 3/10; the cell is a uniform column
// and a row in 1..1000; a set stores
// (ra * 3 + rb) % 100001; a get builds a formula
// naming that cell plus, alternating by the kind
// draw, a constant (ra + rb) % 100001 or the
// transposed cell. Every get_value result folds into
// the checksum by (check * 131 + got) % 1000000007.
// Cell names and formula strings are built inside
// the timed region for every implementation, and
// every implementation parses them back. The C
// mirror stores the sheet as a dense static grid
// indexed by the parsed (column, row) -- the
// solution arm's mechanism rather than the star
// arm's name-keyed map, since a hand-rolled string
// hash would measure the hash table more than the
// workload; the strings built, parsed and folded
// are the same either way.

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 grid[26][1000];

static void set_cell(const char *cell, i64 value) {
    grid[cell[0] - 'A'][atoll(cell + 1) - 1] = value;
}

static void reset_cell(const char *cell) {
    grid[cell[0] - 'A'][atoll(cell + 1) - 1] = 0;
}

static i64 operand(const char *part, const char **end) {
    if (part[0] >= 'A' && part[0] <= 'Z') {
        i64 row = strtoll(part + 1, (char **)end, 10);
        return grid[part[0] - 'A'][row - 1];
    }
    return strtoll(part, (char **)end, 10);
}

static i64 get_value(const char *formula) {
    const char *p = formula + 1;
    i64 total = operand(p, &p);
    p++; /* skip the '+' */
    total += operand(p, &p);
    return total;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static i64 fold(i64 check, i64 got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    i64 seed = 3484;
    i64 check = 0;
    char cell[16];
    char formula[32];
    for (int i = 0; i < 500000; i++) {
        i64 rk = next_random(&seed);
        i64 ra = next_random(&seed);
        i64 rb = next_random(&seed);
        snprintf(cell, sizeof cell, "%c%lld",
                 (char)('A' + ra % 26), 1 + rb % 1000);
        if (rk % 10 < 5) {
            set_cell(cell, (ra * 3 + rb) % 100001);
        } else if (rk % 10 < 7) {
            reset_cell(cell);
        } else {
            if (rk % 2 == 0) {
                snprintf(formula, sizeof formula,
                         "=%s+%lld", cell,
                         (ra + rb) % 100001);
            } else {
                snprintf(formula, sizeof formula,
                         "=%s+%c%lld", cell,
                         (char)('A' + rb % 26),
                         1 + ra % 1000);
            }
            check = fold(check, get_value(formula));
        }
    }
    printf("500000 ops: checksum %lld\n", check);
    return 0;
}
