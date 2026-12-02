// LeetCode #1996: The Number of Weak Characters in the Game -- bench, the
// ★ arm in C
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000

typedef struct {
    long long attack, defense;
} Character;

static int by_attack_down(const void *x, const void *y) {
    const Character *p = x, *q = y;
    if (p->attack != q->attack) return p->attack < q->attack ? 1 : -1;
    return (p->defense > q->defense) - (p->defense < q->defense);
}

static long long number_of_weak_characters(const Character *properties, int n) {
    Character *sorted = malloc(sizeof(Character) * n);
    memcpy(sorted, properties, sizeof(Character) * n);
    qsort(sorted, n, sizeof(Character), by_attack_down);
    long long most = 0, weak = 0;
    for (int i = 0; i < n; i++) {
        if (sorted[i].defense < most) weak++;
        if (sorted[i].defense > most) most = sorted[i].defense;
    }
    free(sorted);
    return weak;
}

static long long seed = 1996;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static Character lists[10][N];

int main(void) {
    for (int t = 0; t < 10; t++)
        for (int i = 0; i < N; i++) {
            lists[t][i].attack = 1 + next_random() % 100000;
            lists[t][i].defense = 1 + next_random() % 100000;
        }
    long long check = 0;
    for (int r = 0; r < 40; r++) {
        check = (check * 31 + number_of_weak_characters(lists[check % 10], N)) % 1000000007;
    }
    printf("40 calls: checksum %lld\n", check);
    return 0;
}
