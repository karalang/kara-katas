// LeetCode #3457 bench -- C: the star arm (qsort once,
// odd days gain the heaviest (d + 1) / 2 pizzas, even days
// gain every second pizza below the spent one) on 100
// random arrays from the LCG: 200000 pizzas each (the
// constraint maximum), weights in 1..100000. The checksum
// folds in each answer.
#include <stdio.h>
#include <stdlib.h>

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long max_weight(long long *p, long long n) {
    qsort(p, (size_t)n, sizeof(long long), cmp_ll);
    long long days = n / 4;
    long long odd = (days + 1) / 2;
    long long even = days / 2;
    long long total = 0;
    for (long long i = 0; i < odd; i++) total += p[n - 1 - i];
    for (long long i = 0; i < even; i++) total += p[n - odd - 2 - 2 * i];
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3457;
    long long check = 0;
    long long *pizzas = malloc(200000 * sizeof(long long));
    for (int c = 0; c < 100; c++) {
        for (long long i = 0; i < 200000; i++) {
            pizzas[i] = 1 + next_random(&seed) % 100000;
        }
        check = (check * 131 + max_weight(pizzas, 200000)) % 1000000007;
    }
    free(pizzas);
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}
