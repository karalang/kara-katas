// LeetCode #3498 bench -- C: the star arm (one
// pass, each term the 1-based index times the
// reversed-alphabet position 'z' - s[i] + 1) on
// 5000 random strings of length 1000 (the
// constraint maximum) over the full alphabet
// from the LCG (seed 3498). Generation is inside
// the timed region. The checksum folds in each
// answer.
#include <stdio.h>

#define N 1000

static char s[N];

static long long reverse_degree(void) {
    long long total = 0;
    for (int i = 0; i < N; i++)
        total += (long long)(i + 1) * ('z' - s[i] + 1);
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3498;
    long long check = 0;
    for (int c = 0; c < 5000; c++) {
        for (int i = 0; i < N; i++)
            s[i] = (char)('a' + next_random(&seed) % 26);
        check = (check * 131 + reverse_degree()) % 1000000007;
    }
    printf("5000 random cases: checksum %lld\n", check);
    return 0;
}
