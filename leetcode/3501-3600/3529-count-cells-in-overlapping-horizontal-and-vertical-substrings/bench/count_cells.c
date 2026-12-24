// LeetCode #3529 bench -- C: the star
// arm (KMP on both flattenings,
// difference-array marking) on 40 grids
// of 200 x 500 cells over the letters
// a..b drawn by the LCG (seed 3529; an
// 8-letter pattern over a..b is drawn
// first). Generation is inside the
// timed region. The checksum folds in
// each grid's answer as
// check = (check * 131 + answer) %
// 1000000007. The grid is one flat
// row-major buffer, which is already
// the horizontal text; the vertical
// text is built from it column by
// column.
#include <stdio.h>
#include <string.h>

#define ROWS 200
#define COLS 500
#define TOTAL (ROWS * COLS)
#define PLEN 8

static unsigned char grid[TOTAL];
static unsigned char vert_text[TOTAL];
static unsigned char pattern[PLEN];
static long long pi[PLEN];
static long long diff[TOTAL + 1];
static unsigned char horiz[TOTAL];
static unsigned char vert[TOTAL];

static void kmp_prefix(void) {
    long long j = 0;
    pi[0] = 0;
    for (int i = 1; i < PLEN; i++) {
        while (j > 0 && pattern[i] != pattern[j])
            j = pi[j - 1];
        if (pattern[i] == pattern[j])
            j++;
        pi[i] = j;
    }
}

static void kmp_marked(
        const unsigned char *text,
        unsigned char *marked) {
    for (int i = 0; i <= TOTAL; i++)
        diff[i] = 0;
    long long j = 0;
    for (int i = 0; i < TOTAL; i++) {
        while (j > 0 && text[i] != pattern[j])
            j = pi[j - 1];
        if (text[i] == pattern[j])
            j++;
        if (j == PLEN) {
            diff[i + 1 - PLEN] += 1;
            diff[i + 1] -= 1;
            j = pi[j - 1];
        }
    }
    long long cover = 0;
    for (int i = 0; i < TOTAL; i++) {
        cover += diff[i];
        marked[i] = cover > 0;
    }
}

static long long count_cells(void) {
    kmp_prefix();
    kmp_marked(grid, horiz);
    int pos = 0;
    for (int c = 0; c < COLS; c++)
        for (int r = 0; r < ROWS; r++)
            vert_text[pos++] = grid[r * COLS + c];
    kmp_marked(vert_text, vert);
    long long answer = 0;
    for (int p = 0; p < TOTAL; p++) {
        int cell = (p % ROWS) * COLS + p / ROWS;
        if (horiz[cell] && vert[p])
            answer++;
    }
    return answer;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3529;
    for (int i = 0; i < PLEN; i++)
        pattern[i] =
            (unsigned char)(97
                + next_random(&seed) % 2);
    long long check = 0;
    for (int g = 0; g < 40; g++) {
        for (int i = 0; i < TOTAL; i++)
            grid[i] =
                (unsigned char)(97
                    + next_random(&seed) % 2);
        check = (check * 131 + count_cells())
            % 1000000007;
    }
    printf("40 grids: checksum %lld\n", check);
    return 0;
}
