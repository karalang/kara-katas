// LeetCode #3391 bench -- C: the star arm (flat
// calloc'd cells, per-layer counts, layers ranked as
// (count, x) pairs -- C has no ordered set, so the
// ranking is a sorted array maintained by
// remove-and-reinsert shifts, and largest_matrix reads
// its last pair) on 150 random cases from the LCG:
// n = 32, 20000 set/unset calls each, largest_matrix
// folded into the checksum after every 64 calls and at
// the end. Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 32

typedef struct {
    long long count;
    long long x;
} Pair;

typedef struct {
    unsigned char *cells;
    long long counts[N];
    Pair ranked[N];
} Matrix3D;

static void matrix_init(Matrix3D *m) {
    m->cells = calloc((size_t)N * N * N, 1);
    memset(m->counts, 0, sizeof(m->counts));
    for (long long x = 0; x < N; x++) {
        m->ranked[x].count = 0;
        m->ranked[x].x = x;
    }
}

/* move layer x's pair to its new count, keeping ranked
   sorted ascending by (count, x) */
static void matrix_move(Matrix3D *m, long long x, long long delta) {
    long long at = 0;
    while (m->ranked[at].x != x) at++;
    Pair pair = m->ranked[at];
    memmove(&m->ranked[at], &m->ranked[at + 1],
            (size_t)(N - 1 - at) * sizeof(Pair));
    m->counts[x] += delta;
    pair.count = m->counts[x];
    long long into = N - 1;
    while (into > 0
           && (m->ranked[into - 1].count > pair.count
               || (m->ranked[into - 1].count == pair.count
                   && m->ranked[into - 1].x > pair.x))) {
        m->ranked[into] = m->ranked[into - 1];
        into--;
    }
    m->ranked[into] = pair;
}

static void matrix_set(Matrix3D *m, long long x, long long y,
                       long long z) {
    long long at = (x * N + y) * N + z;
    if (!m->cells[at]) {
        m->cells[at] = 1;
        matrix_move(m, x, 1);
    }
}

static void matrix_unset(Matrix3D *m, long long x, long long y,
                         long long z) {
    long long at = (x * N + y) * N + z;
    if (m->cells[at]) {
        m->cells[at] = 0;
        matrix_move(m, x, -1);
    }
}

static long long matrix_largest(const Matrix3D *m) {
    return m->ranked[N - 1].x;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold(long long check, long long value) {
    return (check * 131 + value + 1) % 1000000007;
}

int main(void) {
    long long seed = 3391;
    long long check = 0;
    for (int c = 0; c < 150; c++) {
        Matrix3D matrix;
        matrix_init(&matrix);
        for (long long op = 0; op < 20000; op++) {
            long long r1 = next_random(&seed);
            long long r2 = next_random(&seed);
            long long x = (r1 / 2) % 32;
            long long y = r2 % 32;
            long long z = (r2 / 32) % 32;
            if (r1 % 2 == 0) {
                matrix_set(&matrix, x, y, z);
            } else {
                matrix_unset(&matrix, x, y, z);
            }
            if (op % 64 == 63) {
                check = fold(check, matrix_largest(&matrix));
            }
        }
        check = fold(check, matrix_largest(&matrix));
        free(matrix.cells);
    }
    printf("150 random cases: checksum %lld\n", check);
    return 0;
}
