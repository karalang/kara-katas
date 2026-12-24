/* LeetCode #2548 bench -- C: the star arm (exact
   cross-multiplication sort by unit price, greedy fill)
   on 20 random cases from the LCG: 1..32768 items each,
   price and weight 1..10000, capacity half the total
   weight so about half the items are taken and the sort
   is the work. Items live in a fixed buffer where the
   others allocate a vector per case. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long price;
    long long weight;
} Item;

static int before(const void *pa, const void *pb) {
    const Item *a = pa;
    const Item *b = pb;
    long long left = b->price * a->weight;
    long long right = a->price * b->weight;
    if (left != right) {
        return left < right ? -1 : 1;
    }
    if (a->price != b->price) {
        return b->price < a->price ? -1 : 1;
    }
    if (a->weight != b->weight) {
        return a->weight < b->weight ? -1 : 1;
    }
    return 0;
}

static double max_price(Item *items, long long n, long long capacity) {
    if (capacity < 0) {
        return -1.0;
    }
    if (capacity == 0) {
        return 0.0;
    }
    qsort(items, (size_t)n, sizeof(Item), before);
    long long remaining = capacity;
    double ans = 0.0;
    for (long long i = 0; i < n; i++) {
        if (remaining == 0) {
            break;
        }
        long long take = items[i].weight < remaining
            ? items[i].weight : remaining;
        ans += (double)take * (double)items[i].price
            / (double)items[i].weight;
        remaining -= take;
    }
    return remaining > 0 ? -1.0 : ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long scaled(double ans) {
    if (ans < 0.0) {
        return -1;
    }
    return (long long)floor(ans * 100000.0 + 0.5);
}

int main(void) {
    long long seed = 2548;
    long long check = 0;
    static Item items[32768];
    for (int c = 0; c < 20; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        long long total_weight = 0;
        for (long long i = 0; i < n; i++) {
            items[i].price = 1 + next_random(&seed) % 10000;
            items[i].weight = 1 + next_random(&seed) % 10000;
            total_weight += items[i].weight;
        }
        long long got = scaled(max_price(items, n, total_weight / 2));
        check = (check * 131 + got) % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
