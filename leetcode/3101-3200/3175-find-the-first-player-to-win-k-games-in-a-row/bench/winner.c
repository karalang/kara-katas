// Mirror of winner.kara's bench (the ★ arm).
#include <stdio.h>
#include <stdlib.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static long long find_winning_player(const long long *skills, long long n, long long k) {
    long long front = 0, wins = 0;
    for (long long i = 1; i < n; i++) {
        if (skills[i] > skills[front]) {
            front = i;
            wins = 1;
        } else {
            wins++;
        }
        if (wins == k) return front;
    }
    return front;
}

int main(void) {
    enum { A = 20, N = 100000 };
    long long seed = 3175;
    long long *arrays = malloc(sizeof(long long) * A * N);
    for (int a = 0; a < A; a++) {
        long long *skills = arrays + (long long)a * N;
        for (long long i = 0; i < N; i++) skills[i] = i + 1;
        for (long long i = N - 1; i >= 1; i--) {
            long long r = next_random(&seed) * 32768;
            r += next_random(&seed);
            long long j = r % (i + 1);
            long long t = skills[i];
            skills[i] = skills[j];
            skills[j] = t;
        }
    }
    long long total = 0, check = 0;
    for (int a = 0; a < A; a++) {
        for (int p = 0; p < 30; p++) {
            long long winner = find_winning_player(arrays + (long long)a * N, N, 1LL << p);
            total += winner;
            check = (check * 31 + winner + 1) % 1000000007;
        }
    }
    printf("20 arrays of 100000 skills, 30 values of k: index sum %lld, checksum %lld\n", total, check);
    free(arrays);
    return 0;
}
