// LeetCode #3476 bench -- C: the star arm (sort the
// workers and the (skill, profit) pairs, sweep skill
// by skill, add the largest untaken profit for the
// additional worker) on 20 random cases of 100000
// workers and 100000 tasks from the LCG, skills in
// 1..1000 and profits in 1..1000000000, at the
// constraint maximum for both counts. The checksum
// folds in each answer.
#include <stdio.h>
#include <stdlib.h>

#define N 100000

typedef struct { long long skill, profit; } Pair;

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static int cmp_pair(const void *a, const void *b) {
    const Pair *x = a;
    const Pair *y = b;
    if (x->skill != y->skill)
        return (x->skill > y->skill) - (x->skill < y->skill);
    return (y->profit > x->profit) - (y->profit < x->profit);
}

static long long max_profit(long long *ws, Pair *pairs) {
    qsort(ws, N, sizeof(long long), cmp_ll);
    qsort(pairs, N, sizeof(Pair), cmp_pair);
    long long total = 0;
    long long best_rest = 0;
    int i = 0, j = 0;
    while (i < N) {
        long long skill = pairs[i].skill;
        while (j < N && ws[j] < skill) j++;
        int hands = 0;
        while (j + hands < N && ws[j + hands] == skill) hands++;
        int end = i;
        while (end < N && pairs[end].skill == skill) end++;
        int taken = hands < end - i ? hands : end - i;
        for (int t = i; t < i + taken; t++) total += pairs[t].profit;
        if (end - i > taken && pairs[i + taken].profit > best_rest)
            best_rest = pairs[i + taken].profit;
        i = end;
        j += hands;
    }
    return total + best_rest;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long workers[N];
    static Pair tasks[N];
    long long seed = 3476;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < N; i++)
            workers[i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < N; i++) {
            tasks[i].skill = 1 + next_random(&seed) % 1000;
            tasks[i].profit = 1 + next_random(&seed) % 1000000000;
        }
        check = (check * 131 + max_profit(workers, tasks))
            % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
