// LeetCode #3494 bench -- C: the star arm
// (prefix skills and the gap between consecutive
// potions, the gap being the maximum over wizards
// i of mana[j] * pref[i + 1] - mana[j + 1] *
// pref[i], plus the last potion's run) on 20
// random instances of n = 400 wizards and m = 400
// potions, skill then mana values in 1..=5000
// from the LCG (seed 3494). Each case runs the
// full 399 x 400 gap scan at constraint-scale
// values, so the scan dominates the 800 draws of
// generation, which is inside the timed region.
// The checksum folds in each answer.
#include <stdio.h>

#define N 400
#define M 400

static long long skill[N];
static long long mana[M];
static long long pref[N + 1];

static long long minimum_time(void) {
    pref[0] = 0;
    for (int i = 0; i < N; i++)
        pref[i + 1] = pref[i] + skill[i];
    long long total = pref[N] * mana[M - 1];
    for (int j = 0; j < M - 1; j++) {
        long long gap = mana[j] * pref[1] - mana[j + 1] * pref[0];
        for (int i = 2; i <= N; i++) {
            long long term =
                mana[j] * pref[i] - mana[j + 1] * pref[i - 1];
            if (term > gap) gap = term;
        }
        total += gap;
    }
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3494;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < N; i++)
            skill[i] = 1 + next_random(&seed) % 5000;
        for (int j = 0; j < M; j++)
            mana[j] = 1 + next_random(&seed) % 5000;
        check = (check * 131 + minimum_time()) % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
