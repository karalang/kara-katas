// LeetCode #1986 bench: ten sets of 14 tasks from 1 to 10, each with a
// session from the longest task to 15, drawn once; then 200 calls of
// the ★ arm, each on the set the checksum so far picks.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t min_sessions(const int64_t *tasks, int n, int64_t session_time) {
    // over every set of tasks done, as a bit mask, the fewest sessions and
    // then the least time used in the last of them, which is all the next
    // task needs to know: it joins the last session if it fits, and opens
    // a new one if not
    int64_t full = (int64_t)1 << n;
    int64_t *sessions = malloc(full * sizeof(int64_t));
    int64_t *used = malloc(full * sizeof(int64_t));
    for (int64_t m = 0; m < full; m++) {
        sessions[m] = INT64_MAX;
        used[m] = 0;
    }
    sessions[0] = 1;
    for (int64_t mask = 0; mask < full; mask++) {
        if (sessions[mask] == INT64_MAX) continue;
        for (int i = 0; i < n; i++) {
            if ((mask >> i) & 1) continue;
            int64_t next = mask | ((int64_t)1 << i);
            int64_t s, u;
            if (used[mask] + tasks[i] <= session_time) {
                s = sessions[mask];
                u = used[mask] + tasks[i];
            } else {
                s = sessions[mask] + 1;
                u = tasks[i];
            }
            if (s < sessions[next] || (s == sessions[next] && u < used[next])) {
                sessions[next] = s;
                used[next] = u;
            }
        }
    }
    int64_t answer = sessions[full - 1];
    free(sessions);
    free(used);
    return answer;
}

static int64_t seed = 1986;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int64_t sets[10][14], times[10];
    for (int s = 0; s < 10; s++) {
        int64_t longest = 0;
        for (int i = 0; i < 14; i++) {
            sets[s][i] = 1 + next_random() % 10;
            if (sets[s][i] > longest) longest = sets[s][i];
        }
        times[s] = longest + next_random() % (16 - longest);
    }
    int64_t check = 0;
    for (int c = 0; c < 200; c++) {
        int64_t k = check % 10;
        check = (check * 31 + min_sessions(sets[k], 14, times[k])) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    return 0;
}
