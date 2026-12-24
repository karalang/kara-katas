/* LeetCode #2361 bench -- C: the star arm (two-state DP) on
   20000 random cases from the LCG: length 1..100, segment costs
   and boarding fee 1..100. Every answer is folded into the
   checksum, so the whole output is forced. Cases and answers
   live in fixed stack arrays where the others allocate. */
#include <stdio.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2361;
    long long check = 0;
    for (int c = 0; c < 20000; c++) {
        long long n = 1 + next_random(&seed) % 100;
        long long fee = 1 + next_random(&seed) % 100;
        long long regular[100];
        long long express[100];
        for (long long i = 0; i < n; i++) {
            regular[i] = 1 + next_random(&seed) % 100;
            express[i] = 1 + next_random(&seed) % 100;
        }
        long long reg = 0;
        long long exp = 1LL << 60;
        for (long long i = 0; i < n; i++) {
            long long next_reg = (reg < exp ? reg : exp) + regular[i];
            long long board = reg + fee;
            long long next_exp = (board < exp ? board : exp) + express[i];
            reg = next_reg;
            exp = next_exp;
            long long got = reg < exp ? reg : exp;
            check = (check * 131 + got) % 1000000007;
        }
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}
