// LeetCode #3565 bench -- C: the star
// arm (gated backtracking with
// connectivity and dead-end pruning,
// starts row-major over cells valued
// 0 or 1, directions up, right, down,
// left) on 4000 grids of 4x5
// generated in the loop from the LCG
// (seed 3565): k uniform in 1..4, the
// twenty cells shuffled by Fisher-
// Yates draws and 1..k placed on the
// first k shuffled cells. Generation
// is inside the timed region for
// every implementation. The sink
// folds each result as got = 0 for no
// path, else path length * 1000 +
// first cell id * 40 + last cell id
// (cell id = row * 5 + col), which is
// deterministic because every mirror
// runs the identical search order;
// the checksum folds as check =
// (check * 131 + got % 1000000007 +
// 1) % 1000000007.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const long long DIRS[4][2] =
    {{-1, 0}, {0, 1}, {1, 0}, {0, -1}};

static int pruned(long long m, long long n,
        long long head, const int *visited,
        long long remaining) {
    int *seen = calloc((size_t)(m * n),
        sizeof(int));
    long long *stack = malloc(
        (size_t)(m * n) * sizeof(long long));
    long long sp = 0;
    stack[sp++] = head;
    seen[head] = 1;
    long long reached = 0;
    while (sp > 0) {
        long long u = stack[--sp];
        long long r = u / n, c = u % n;
        for (int t = 0; t < 4; t++) {
            long long x = r + DIRS[t][0];
            long long y = c + DIRS[t][1];
            if (x >= 0 && x < m && y >= 0
                    && y < n) {
                long long v = x * n + y;
                if (!visited[v] && !seen[v]) {
                    seen[v] = 1;
                    reached += 1;
                    stack[sp++] = v;
                }
            }
        }
    }
    free(seen);
    free(stack);
    if (reached != remaining) return 1;
    long long ends = 0;
    for (long long u = 0; u < m * n; u++) {
        if (visited[u]) continue;
        long long r = u / n, c = u % n;
        long long degree = 0, sole = -1;
        for (int t = 0; t < 4; t++) {
            long long x = r + DIRS[t][0];
            long long y = c + DIRS[t][1];
            if (x >= 0 && x < m && y >= 0
                    && y < n) {
                long long v = x * n + y;
                if (!visited[v] || v == head) {
                    degree += 1;
                    sole = v;
                }
            }
        }
        if (degree == 0) return 1;
        if (degree == 1) {
            ends += 1;
            if (ends > 1) return 1;
            if (sole == head && remaining > 1)
                return 1;
        }
    }
    return 0;
}

static int dfs(const long long *flat,
        long long m, long long n, long long k,
        long long u, long long nxt,
        int *visited, long long *path,
        long long *path_len) {
    visited[u] = 1;
    path[(*path_len)++] = u;
    long long after =
        flat[u] == nxt ? nxt + 1 : nxt;
    if (*path_len == m * n) {
        if (after > k) return 1;
        (*path_len)--;
        visited[u] = 0;
        return 0;
    }
    if (!pruned(m, n, u, visited,
            m * n - *path_len)) {
        long long r = u / n, c = u % n;
        for (int t = 0; t < 4; t++) {
            long long x = r + DIRS[t][0];
            long long y = c + DIRS[t][1];
            if (x >= 0 && x < m && y >= 0
                    && y < n) {
                long long v = x * n + y;
                if (!visited[v]
                        && (flat[v] == 0
                            || flat[v] == after)) {
                    if (dfs(flat, m, n, k, v,
                            after, visited, path,
                            path_len))
                        return 1;
                }
            }
        }
    }
    (*path_len)--;
    visited[u] = 0;
    return 0;
}

/* Returns path length (0 if none); path
   holds cell ids. Grid is flat m x n. */
static long long find_path(
        const long long *flat, long long m,
        long long n, long long k,
        long long *path) {
    int *visited = calloc((size_t)(m * n),
        sizeof(int));
    long long path_len = 0;
    for (long long s = 0; s < m * n; s++) {
        if (flat[s] == 0 || flat[s] == 1) {
            if (dfs(flat, m, n, k, s, 1,
                    visited, path, &path_len)) {
                free(visited);
                return path_len;
            }
        }
    }
    free(visited);
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3565;
    long long check = 0;
    for (long long c = 0; c < 4000; c++) {
        long long k = 1 + next_random(&seed) % 4;
        long long cells[20];
        for (long long i = 0; i < 20; i++)
            cells[i] = i;
        for (long long i = 19; i > 0; i--) {
            long long j =
                next_random(&seed) % (i + 1);
            long long tmp = cells[i];
            cells[i] = cells[j];
            cells[j] = tmp;
        }
        long long flat[20] = {0};
        for (long long v = 1; v <= k; v++)
            flat[cells[v - 1]] = v;
        long long path[20];
        long long len =
            find_path(flat, 4, 5, k, path);
        long long got = 0;
        if (len > 0)
            got = len * 1000 + path[0] * 40
                + path[len - 1];
        check = (check * 131
            + got % 1000000007LL + 1)
            % 1000000007LL;
    }
    printf("4000 cases: checksum %lld\n",
           check);
    return 0;
}
