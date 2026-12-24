// LeetCode #1989 bench -- C: the star arm (two-pointer greedy
// over the catcher and target index queues) on 100 rounds of 50000-element random teams from the LCG (each person 0 or 1, dist 1 to 4 drawn first each round).
#include <stdio.h>
#include <stdlib.h>

static long long max_people_caught_tag(const long long *team, long long n, long long dist) {
    long long *catchers = malloc((size_t)n * sizeof(long long));
    long long *targets = malloc((size_t)n * sizeof(long long));
    if (!catchers || !targets) exit(1);
    long long nc = 0, nt = 0;
    for (long long i = 0; i < n; i++) {
        if (team[i] == 1) catchers[nc++] = i;
        else targets[nt++] = i;
    }
    long long i = 0, j = 0, caught = 0;
    while (i < nc && j < nt) {
        if (targets[j] < catchers[i] - dist) {
            j++;
        } else if (targets[j] <= catchers[i] + dist) {
            caught++;
            i++;
            j++;
        } else {
            i++;
        }
    }
    free(catchers);
    free(targets);
    return caught;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    const long long n = 50000;
    long long *team = malloc((size_t)n * sizeof(long long));
    if (!team) return 1;
    long long seed = 1989;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        long long dist = 1 + next_random(&seed) % 4;
        for (long long i = 0; i < n; i++) team[i] = next_random(&seed) % 2;
        long long got = max_people_caught_tag(team, n, dist);
        check = (check * 131 + got) % 1000000007;
    }
    free(team);
    printf("100 rounds of 50000 random teams: checksum %lld\n", check);
    return 0;
}
