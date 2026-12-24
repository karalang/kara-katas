/* LeetCode #2445 bench -- C: the star arm (parity to the
   root) on 200 random cases from the LCG: 1..100000 nodes and 1..100000 queries each. The arrays live in fixed buffers
   where the others allocate a vector per case. */
#include <stdio.h>
#include <stdlib.h>

static long long count_from(long long v, long long parity, long long n,
                            const long long *flip) {
    long long here = parity ^ flip[v];
    long long total = here;
    if (2 * v <= n) total += count_from(2 * v, here, n, flip);
    if (2 * v + 1 <= n) total += count_from(2 * v + 1, here, n, flip);
    return total;
}

static long long number_of_nodes(long long n, const long long *queries,
                                 long long qlen) {
    long long *flip = calloc((size_t)(n + 1), sizeof(long long));
    for (long long i = 0; i < qlen; i++) flip[queries[i]] ^= 1;
    long long got = count_from(1, 0, n, flip);
    free(flip);
    return got;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2445;
    long long check = 0;
    static long long queries[100000];
    for (int c = 0; c < 200; c++) {
        long long n = 1 + next_random(&seed) % 100000;
        long long qlen = 1 + next_random(&seed) % 100000;
        for (long long i = 0; i < qlen; i++) {
            queries[i] = 1 + next_random(&seed) % n;
        }
        long long got = number_of_nodes(n, queries, qlen);
        check = (check * 131 + got) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
