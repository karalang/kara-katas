/* LeetCode #2408 bench -- C: the star arm on 200 cases of
   400 operations from the LCG: eight tables a..h with 1..3
   columns, each operation drawing kind, table (one past the
   last is the unknown "zz"), row width and one-letter cells,
   row id 0..15 and column id 0..4, in that order. C has no
   hash map, so the tables are a fixed array scanned by name
   and rows are one-letter cells in fixed arrays with an alive
   flag where the others keep an empty tombstone row. */
#include <stdio.h>
#include <string.h>

#define MAX_ROWS 400
#define MAX_COLS 3

typedef struct {
    char name;
    long long columns;
    long long nrows;
    char cells[MAX_ROWS][MAX_COLS];
    int alive[MAX_ROWS];
} Table;

static Table tables[8];

static Table *find_table(const char *name) {
    if (name[1] != '\0') return NULL;
    for (int i = 0; i < 8; i++) {
        if (tables[i].name == name[0]) return &tables[i];
    }
    return NULL;
}

static int ins(const char *name, const char *row, long long width) {
    Table *t = find_table(name);
    if (t == NULL || width != t->columns) return 0;
    for (long long c = 0; c < width; c++) t->cells[t->nrows][c] = row[c];
    t->alive[t->nrows] = 1;
    t->nrows++;
    return 1;
}

static void rmv(const char *name, long long row_id) {
    Table *t = find_table(name);
    if (t != NULL && row_id >= 1 && row_id <= t->nrows) {
        t->alive[row_id - 1] = 0;
    }
}

static void sel(const char *name, long long row_id, long long column_id,
                char *out) {
    Table *t = find_table(name);
    if (t == NULL || row_id < 1 || row_id > t->nrows ||
        !t->alive[row_id - 1] || column_id < 1 ||
        column_id > t->columns) {
        strcpy(out, "<null>");
        return;
    }
    out[0] = t->cells[row_id - 1][column_id - 1];
    out[1] = '\0';
}

static void exp_table(const char *name, char *out) {
    Table *t = find_table(name);
    char *p = out;
    *p++ = '[';
    if (t != NULL) {
        int first = 1;
        for (long long i = 0; i < t->nrows; i++) {
            if (!t->alive[i]) continue;
            if (!first) *p++ = ';';
            first = 0;
            p += sprintf(p, "%lld", i + 1);
            for (long long c = 0; c < t->columns; c++) {
                *p++ = ',';
                *p++ = t->cells[i][c];
            }
        }
    }
    *p++ = ']';
    *p = '\0';
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long tally(const char *answer, long long check) {
    for (const char *p = answer; *p; p++) {
        check = (check * 131 + (unsigned char)*p) % 1000000007;
    }
    return (check * 131 + 1) % 1000000007;
}

int main(void) {
    const char *names[8] = {"a", "b", "c", "d", "e", "f", "g", "h"};
    long long columns[8] = {1, 2, 3, 1, 2, 3, 1, 2};
    long long seed = 2408;
    long long check = 0;
    static char answer[8192];
    for (int tc = 0; tc < 200; tc++) {
        for (int i = 0; i < 8; i++) {
            tables[i].name = names[i][0];
            tables[i].columns = columns[i];
            tables[i].nrows = 0;
        }
        for (int op = 0; op < 400; op++) {
            long long kind = next_random(&seed) % 4;
            long long table = next_random(&seed) % 9;
            const char *name = table == 8 ? "zz" : names[table];
            long long width = 1 + next_random(&seed) % 4;
            char row[4];
            for (long long c = 0; c < width; c++) {
                row[c] = (char)(97 + next_random(&seed) % 26);
            }
            long long row_id = next_random(&seed) % 16;
            long long column_id = next_random(&seed) % 5;
            if (kind == 0) {
                strcpy(answer, ins(name, row, width) ? "true" : "false");
            } else if (kind == 1) {
                rmv(name, row_id);
                strcpy(answer, "null");
            } else if (kind == 2) {
                sel(name, row_id, column_id, answer);
            } else {
                exp_table(name, answer);
            }
            check = tally(answer, check);
        }
    }
    printf("200 cases of 400 operations: checksum %lld\n", check);
    return 0;
}
