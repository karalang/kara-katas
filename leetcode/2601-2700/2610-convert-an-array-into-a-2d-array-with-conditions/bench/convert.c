// LeetCode #2610: Convert an Array Into a 2D Array With Conditions -- the
// ★ arm in C, benched: the k-th copy of a number goes in row k - 1, each
// row a growable array, and the same workload as convert.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *items;
    int64_t len, cap;
} Row;

static void push(Row *row, int64_t x) {
    if (row->len == row->cap) {
        row->cap = row->cap ? 2 * row->cap : 4;
        row->items = realloc(row->items, row->cap * sizeof(int64_t));
    }
    row->items[row->len++] = x;
}

// the rows into *out, their count returned
static int64_t find_matrix(const int64_t *nums, int64_t n, Row **out) {
    int64_t *copies = calloc(n + 1, sizeof(int64_t));
    Row *rows = NULL;
    int64_t count = 0, cap = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t x = nums[i];
        int64_t row = copies[x];
        if (row == count) {
            if (count == cap) {
                cap = cap ? 2 * cap : 4;
                rows = realloc(rows, cap * sizeof(Row));
            }
            rows[count++] = (Row){NULL, 0, 0};
        }
        push(&rows[row], x);
        copies[x]++;
    }
    free(copies);
    *out = rows;
    return count;
}

static int64_t seed = 2610;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t n = 100000;
    int64_t *nums = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) nums[i] = next_random() % 1000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 100; pass++) {
        for (int r = 0; r < 10; r++) {
            int64_t hi = next_random();
            int64_t i = (hi * 32768 + next_random()) % n;
            nums[i] = next_random() % 1000 + 1;
        }
        Row *rows;
        int64_t count = find_matrix(nums, n, &rows);
        check = (check * 31 + count + pass) % 1000000007;
        for (int64_t r = 0; r < count; r++) {
            check = (check * 31 + rows[r].len * 1001 + rows[r].items[0]) % 1000000007;
            free(rows[r].items);
        }
        free(rows);
    }
    printf("100 passes over 100000 numbers: checksum %lld\n", (long long)check);
    free(nums);
    return 0;
}
