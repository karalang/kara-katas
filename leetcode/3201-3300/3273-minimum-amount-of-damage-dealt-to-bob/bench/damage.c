// LeetCode #3273 -- the bench, in C, the same as damage.kara: the
// enemies' indices sorted by damage per second of Bob's attacks,
// compared cross-multiplied, then each charged for the seconds that pass
// before it falls.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static const int64_t *sort_damage, *sort_time;

static int compare(const void *x, const void *y) {
    int64_t a = *(const int64_t *)x, b = *(const int64_t *)y;
    int64_t left = sort_damage[b] * sort_time[a], right = sort_damage[a] * sort_time[b];
    return (left > right) - (left < right);
}

static int64_t min_damage(int64_t power, const int64_t *damage, const int64_t *health, int64_t n) {
    int64_t *time = malloc(sizeof(int64_t) * n);
    int64_t *order = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) {
        time[i] = (health[i] + power - 1) / power;
        order[i] = i;
    }
    sort_damage = damage;
    sort_time = time;
    qsort(order, n, sizeof(int64_t), compare);
    int64_t elapsed = 0, total = 0;
    for (int64_t k = 0; k < n; k++) {
        elapsed += time[order[k]];
        total += damage[order[k]] * elapsed;
    }
    free(time);
    free(order);
    return total;
}

static int64_t seed = 3273;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 100000 enemies, the constraints' most, damage and health from 1 to
    // 10^4, fought with 12 powers from 1 to 10^4, all drawn before any
    // is answered
    int64_t *damage = malloc(sizeof(int64_t) * N);
    int64_t *health = malloc(sizeof(int64_t) * N);
    for (int i = 0; i < N; i++) damage[i] = 1 + next_random() % 10000;
    for (int i = 0; i < N; i++) health[i] = 1 + next_random() % 10000;
    int64_t powers[12] = {1, 2, 3, 5, 8, 13, 37, 100, 271, 1000, 4096, 10000};
    int64_t total = 0, check = 0;
    for (int p = 0; p < 12; p++) {
        int64_t answer = min_damage(powers[p], damage, health, N);
        total += answer % 1000000007;
        check = (check * 31 + answer) % 1000000007;
    }
    free(damage);
    free(health);
    printf("100000 enemies, 12 powers: damage sum mod p %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
