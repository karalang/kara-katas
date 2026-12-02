// LeetCode #1899: Merge Triplets to Form Target Triplet --
// the bench in C: the ★ arm over 500 calls on 20 lists of 10^5 random
// triplets, built once, each call's list drawn from the checksum so far.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#define N 100000

static bool merge_triplets(int64_t (*triplets)[3], int64_t n, const int64_t *target) {
    bool met[3] = {false, false, false};
    for (int64_t k = 0; k < n; k++) {
        const int64_t *t = triplets[k];
        if (t[0] <= target[0] && t[1] <= target[1] && t[2] <= target[2])
            for (int i = 0; i < 3; i++)
                if (t[i] == target[i])
                    met[i] = true;
    }
    return met[0] && met[1] && met[2];
}

static int64_t seed = 1899;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[20][N][3];
static int64_t targets[20][3];

int main(void) {
    for (int c = 0; c < 20; c++) {
        for (int k = 0; k < N; k++)
            for (int i = 0; i < 3; i++)
                cases[c][k][i] = 1 + next_random() % 1000;
        int64_t *target = targets[c];
        target[0] = target[1] = target[2] = 0;
        for (int k = 0; k < 100; k++)
            for (int i = 0; i < 3; i++)
                if (cases[c][k * 1000][i] > target[i])
                    target[i] = cases[c][k * 1000][i];
        if (c % 2 == 1)
            target[c % 3] += 1;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 500; call++) {
        int64_t c = (check * 7 + call) % 20;
        check = (check * 31 + (merge_triplets(cases[c], N, targets[c]) ? 2 : 1)) % 1000000007;
    }
    printf("500 calls: checksum %lld\n", (long long)check);
    return 0;
}
