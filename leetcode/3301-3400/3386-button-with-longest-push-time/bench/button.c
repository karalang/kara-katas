// LeetCode #3386 bench -- mirrors button.kara: one walk over the events,
// each press's time the gap since the press before, the longest kept with
// its button, a tie going to the smaller index.
#include <stdint.h>
#include <stdio.h>

static int64_t button_with_longest_time(int64_t (*events)[2], int64_t n) {
    int64_t best_index = events[0][0];
    int64_t best_time = events[0][1];
    for (int64_t i = 1; i < n; i++) {
        int64_t index = events[i][0], took = events[i][1] - events[i - 1][1];
        if (took > best_time || (took == best_time && index < best_index)) {
            best_index = index;
            best_time = took;
        }
    }
    return best_index;
}

// ---- the bench --------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    // 1000 events, the constraints' most, buttons up to 10^5 and gaps of 1
    // to 100, drawn once; then 60000 rounds, the r-th giving one press a
    // new button and a new time between its neighbours, and answering
    int64_t seed = 3386;
    enum { N = 1000 };
    static int64_t events[N][2];
    int64_t time = 0;
    for (int64_t k = 0; k < N; k++) {
        time += 1 + next_random(&seed) % 100;
        events[k][0] = 1 + next_random(&seed) % 100000;
        events[k][1] = time;
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 60000; r++) {
        int64_t i = 1 + r * 7919 % (N - 2);
        events[i][0] = 1 + next_random(&seed) % 100000;
        int64_t low = events[i - 1][1], high = events[i + 1][1];
        if (high - low > 1) events[i][1] = low + 1 + next_random(&seed) % (high - low - 1);
        int64_t got = button_with_longest_time(events, N);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("60000 rounds over 1000 events: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
