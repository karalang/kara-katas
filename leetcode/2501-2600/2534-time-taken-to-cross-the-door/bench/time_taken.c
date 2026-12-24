/* LeetCode #2534 bench -- C: the star arm (event-driven
   two-queue simulation, head-index queues, idle jump) on 50
   random cases from the LCG: 1..32768 persons each, arrivals
   advancing one second about every fourth person so queues
   build up and both preferences run in long stretches,
   state a coin flip from the same draw. The arrays live in
   fixed buffers where the others allocate a vector per
   case. */
#include <stdio.h>

static void time_taken(const long long *arrival, const long long *state,
                       long long n, long long *ans) {
    static long long enter[32768];
    static long long exit_[32768];
    long long enter_len = 0, exit_len = 0;
    long long enter_head = 0, exit_head = 0;
    long long i = 0, t = 0, pref = 1;
    while (i < n || enter_head < enter_len || exit_head < exit_len) {
        if (enter_head >= enter_len && exit_head >= exit_len
                && i < n && arrival[i] > t) {
            t = arrival[i];
            pref = 1;
        }
        while (i < n && arrival[i] <= t) {
            if (state[i] == 0) {
                enter[enter_len++] = i;
            } else {
                exit_[exit_len++] = i;
            }
            i += 1;
        }
        int choose_enter = enter_head < enter_len
            && (pref == 0 || exit_head >= exit_len);
        if (choose_enter) {
            ans[enter[enter_head++]] = t;
            pref = 0;
        } else {
            ans[exit_[exit_head++]] = t;
            pref = 1;
        }
        t += 1;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2534;
    long long check = 0;
    static long long arrival[32768];
    static long long state[32768];
    static long long ans[32768];
    for (int c = 0; c < 50; c++) {
        long long n = 1 + next_random(&seed) % 32768;
        long long t = 0;
        for (long long i = 0; i < n; i++) {
            long long r = next_random(&seed);
            if (i > 0 && (r / 2) % 4 == 0) {
                t += 1;
            }
            arrival[i] = t;
            state[i] = r % 2;
        }
        time_taken(arrival, state, n, ans);
        for (long long i = 0; i < n; i++) {
            check = (check * 131 + ans[i]) % 1000000007;
        }
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
