// LeetCode #3443 bench -- C: the star arm
// (prefix counts, dist + 2 * min(k, minorities)
// per prefix) on 500 random walks from the LCG:
// 8000..12000 steps over N/S/E/W and k in 0..n.
// The checksum folds in each case's answer.
// Generation is inside the timed region.
#include <stdio.h>
#include <stdlib.h>

static long long maximum_manhattan_distance_after_k_changes(const char *s,
                                                            long long k) {
    long long north = 0, south = 0, east = 0, west = 0;
    long long best = 0;
    for (const char *p = s; *p; p++) {
        if (*p == 'N') north++;
        else if (*p == 'S') south++;
        else if (*p == 'E') east++;
        else west++;
        long long dy = north - south;
        long long dx = east - west;
        long long dist = (dy < 0 ? -dy : dy) + (dx < 0 ? -dx : dx);
        long long minorities =
            (north < south ? north : south) + (east < west ? east : west);
        long long candidate = dist + 2 * (k < minorities ? k : minorities);
        if (candidate > best) best = candidate;
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const char *dirs = "NSEW";
    long long seed = 3443;
    long long check = 0;
    char *s = malloc(12001);
    for (int c = 0; c < 500; c++) {
        long long n = 8000 + next_random(&seed) % 4001;
        long long k = next_random(&seed) % (n + 1);
        for (long long i = 0; i < n; i++) {
            s[i] = dirs[next_random(&seed) % 4];
        }
        s[n] = '\0';
        check = (check * 131 +
                 maximum_manhattan_distance_after_k_changes(s, k)) %
                1000000007;
    }
    free(s);
    printf("500 queries: checksum %lld\n", check);
    return 0;
}
