// LeetCode #3568 bench -- C: the star
// arm (breadth-first search over
// (cell, collected-litter mask) with
// best-energy dominance, directions
// up, right, down, left) on 100 grids
// of 12x12 generated in the loop from
// the LCG (seed 3568): energy uniform
// in 7..12, the 144 cells shuffled by
// Fisher-Yates draws, the start and
// 10 litter placed on the first
// eleven shuffled cells, and each
// remaining cell an obstacle with
// probability 2/10, a reset with
// probability 1/10, else empty.
// Generation is inside the timed
// region for every implementation.
// The sink folds each answer as check
// = (check * 131 + got + 1) %
// 1000000007, the +1 keeping -1
// answers distinct in the fold.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const long long DIRS[4][2] =
    {{-1, 0}, {0, 1}, {1, 0}, {0, -1}};

static long long min_moves(char grid[][13],
        long long m, long long n,
        long long energy) {
    long long *kind = calloc((size_t)(m * n),
        sizeof(long long));
    long long *litter = malloc((size_t)(m * n)
        * sizeof(long long));
    for (long long i = 0; i < m * n; i++)
        litter[i] = -1;
    long long start = -1;
    long long nl = 0;
    for (long long i = 0; i < m; i++) {
        for (long long j = 0; j < n; j++) {
            long long cell = i * n + j;
            char ch = grid[i][j];
            if (ch == 'S') {
                kind[cell] = 1;
                start = cell;
            } else if (ch == 'L') {
                kind[cell] = 2;
                litter[cell] = nl;
                nl += 1;
            } else if (ch == 'R') {
                kind[cell] = 3;
            } else if (ch == 'X') {
                kind[cell] = 4;
            }
        }
    }
    long long answer = -1;
    if (nl == 0) {
        answer = 0;
    } else if (start >= 0) {
        long long full = (1LL << nl) - 1;
        long long cap = (m * n) << nl;
        long long *best = malloc((size_t)cap
            * sizeof(long long));
        for (long long i = 0; i < cap; i++)
            best[i] = -1;
        long long qcap = 1024;
        long long *queue = malloc((size_t)qcap * 4
            * sizeof(long long));
        long long qhead = 0;
        long long qtail = 0;
        best[start << nl] = energy;
        queue[qtail * 4] = start;
        queue[qtail * 4 + 1] = 0;
        queue[qtail * 4 + 2] = energy;
        queue[qtail * 4 + 3] = 0;
        qtail += 1;
        while (qhead < qtail) {
            long long cell = queue[qhead * 4];
            long long mask = queue[qhead * 4 + 1];
            long long e = queue[qhead * 4 + 2];
            long long d = queue[qhead * 4 + 3];
            qhead += 1;
            if (mask == full) {
                answer = d;
                break;
            }
            if (e == 0)
                continue;
            long long r = cell / n;
            long long c = cell % n;
            for (int t = 0; t < 4; t++) {
                long long x = r + DIRS[t][0];
                long long y = c + DIRS[t][1];
                if (x < 0 || x >= m || y < 0
                        || y >= n)
                    continue;
                long long v = x * n + y;
                if (kind[v] == 4)
                    continue;
                long long nmask = mask;
                if (kind[v] == 2)
                    nmask = mask
                        | (1LL << litter[v]);
                long long ne = kind[v] == 3
                    ? energy : e - 1;
                long long idx = (v << nl) | nmask;
                if (best[idx] >= ne)
                    continue;
                best[idx] = ne;
                if (qtail == qcap) {
                    qcap *= 2;
                    queue = realloc(queue,
                        (size_t)qcap * 4
                            * sizeof(long long));
                }
                queue[qtail * 4] = v;
                queue[qtail * 4 + 1] = nmask;
                queue[qtail * 4 + 2] = ne;
                queue[qtail * 4 + 3] = d + 1;
                qtail += 1;
            }
        }
        free(best);
        free(queue);
    }
    free(kind);
    free(litter);
    return answer;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3568;
    long long check = 0;
    for (int tc = 0; tc < 100; tc++) {
        long long energy = 7 + next_random(&seed) % 6;
        long long cells[144];
        for (int i = 0; i < 144; i++)
            cells[i] = i;
        for (long long i = 143; i > 0; i--) {
            long long j = next_random(&seed) % (i + 1);
            long long tmp = cells[i];
            cells[i] = cells[j];
            cells[j] = tmp;
        }
        char grid[12][13];
        for (int i = 0; i < 12; i++) {
            memset(grid[i], '.', 12);
            grid[i][12] = '\0';
        }
        grid[cells[0] / 12][cells[0] % 12] = 'S';
        for (int v = 0; v < 10; v++) {
            long long cell = cells[1 + v];
            grid[cell / 12][cell % 12] = 'L';
        }
        for (int idx = 11; idx < 144; idx++) {
            long long cell = cells[idx];
            long long draw = next_random(&seed) % 10;
            if (draw < 2)
                grid[cell / 12][cell % 12] = 'X';
            else if (draw == 2)
                grid[cell / 12][cell % 12] = 'R';
        }
        long long got = min_moves(grid, 12, 12,
            energy);
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    printf("100 cases: checksum %lld\n", check);
    return 0;
}
