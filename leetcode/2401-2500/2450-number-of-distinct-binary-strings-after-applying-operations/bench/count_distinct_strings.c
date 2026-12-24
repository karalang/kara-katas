/* LeetCode #2450 bench -- C: the star arm (closed form
   2^(n - k + 1) by binary exponentiation) on 2000 random
   cases from the LCG: 1..10000 bits each, k uniform in
   1..n. The arm itself only reads the length, so this
   mostly measures generating the strings. The string lives
   in a fixed stack buffer where the others allocate. */
#include <stdio.h>
#include <string.h>

static long long count_distinct_strings(const char *s, long long k) {
    long long exp = (long long)strlen(s) - k + 1;
    long long base = 2;
    long long ans = 1;
    while (exp > 0) {
        if (exp % 2 == 1) ans = ans * base % 1000000007;
        base = base * base % 1000000007;
        exp /= 2;
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2450;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long n = 1 + next_random(&seed) % 10000;
        char s[10001];
        for (long long i = 0; i < n; i++) {
            s[i] = (char)('0' + next_random(&seed) % 2);
        }
        s[n] = '\0';
        long long k = 1 + next_random(&seed) % n;
        long long got = count_distinct_strings(s, k);
        check = (check * 131 + got) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
