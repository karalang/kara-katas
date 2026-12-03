// LeetCode #3259 -- two running bests: the most energy over the hours so
// far ending with drink A this hour, and with drink B. Drinking A this
// hour follows A last hour, or B two hours ago with last hour lost to
// the switch. Four numbers carry the last two hours. O(n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CASES 36
#define HOURS 100000

static int64_t seed = 3259;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t max_energy_boost(const int64_t *a, const int64_t *b, int64_t n) {
    // (a1, b1): the bests ending at the last hour; (a2, b2): the hour before
    int64_t a2 = 0, b2 = 0, a1 = 0, b1 = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t with_a = (a1 > b2 ? a1 : b2) + a[i];
        int64_t with_b = (b1 > a2 ? b1 : a2) + b[i];
        a2 = a1;
        b2 = b1;
        a1 = with_a;
        b1 = with_b;
    }
    return a1 > b1 ? a1 : b1;
}

static int64_t *random_drinks(int64_t n, int64_t high) {
    // n drinks of energy 1 to high; a value is drawn from two random
    // numbers, since one reaches only 32767
    int64_t *drinks = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) {
        int64_t x = next_random();
        int64_t y = next_random();
        drinks[i] = 1 + (x * 32768 + y) % high;
    }
    return drinks;
}

int main(void) {
    // 36 pairs of 100000 hours, the constraints' most, energy 1 to
    // 100000, all drawn before any is answered
    int64_t *as[CASES], *bs[CASES];
    for (int c = 0; c < CASES; c++) {
        as[c] = random_drinks(HOURS, 100000);
        bs[c] = random_drinks(HOURS, 100000);
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t best = max_energy_boost(as[c], bs[c], HOURS);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    for (int c = 0; c < CASES; c++) {
        free(as[c]);
        free(bs[c]);
    }
    printf("36 pairs of 100000 hours: energy sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
