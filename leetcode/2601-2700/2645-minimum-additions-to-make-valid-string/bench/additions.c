// LeetCode #2645: Minimum Additions to Make Valid String -- the ★ arm in
// C, benched: a new copy of "abc" wherever a letter is not after the one
// before it, 3 per copy minus the length, and the same workload as
// additions.kara.

#include <stdint.h>
#include <stdio.h>

#define N 1000000

static int64_t seed = 2645;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char letters[N];

static int64_t add_minimum(void) {
    int64_t copies = 1;
    for (int i = 1; i < N; i++)
        if (letters[i] <= letters[i - 1]) copies++;
    return 3 * copies - N;
}

int main(void) {
    const char *abc = "abc";
    for (int i = 0; i < N; i++) letters[i] = abc[next_random() % 3];
    int64_t check = 0;
    for (int64_t pass = 0; pass < 150; pass++) {
        for (int k = 0; k < 100; k++) {
            int64_t hi = next_random();
            int64_t i = (hi * 32768 + next_random()) % N;
            letters[i] = abc[next_random() % 3];
        }
        check = (check * 1009 + add_minimum() + pass) % 1000000007;
    }
    printf("150 passes over 1000000 letters: checksum %lld\n", (long long)check);
    return 0;
}
