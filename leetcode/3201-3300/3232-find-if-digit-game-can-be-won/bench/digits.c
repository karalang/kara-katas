// LeetCode #3232 -- Alice takes the side with the larger sum: the
// single-digit numbers or the double-digit ones. She loses only when
// the two sums are equal. O(n)
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

static bool can_alice_win(const int64_t *nums, int n) {
    int64_t single = 0, dbl = 0;
    for (int i = 0; i < n; i++) {
        if (nums[i] < 10) single += nums[i];
        else dbl += nums[i];
    }
    return single != dbl;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

enum { ARRAYS = 20000, MAX = 100 };
static int64_t arrays[ARRAYS][MAX];
static int lengths[ARRAYS];

int main(void) {
    int64_t seed = 3232;
    for (int a = 0; a < ARRAYS; a++) {
        int n = 0;
        if (next_random(&seed) % 2 == 0) {
            for (int i = 0; i < 100; i++) {
                if (next_random(&seed) % 2 == 0) arrays[a][n++] = 1 + next_random(&seed) % 9;
                else arrays[a][n++] = 10 + next_random(&seed) % 90;
            }
        } else {
            int64_t doubles = 1 + next_random(&seed) % 4, owed = 0;
            for (int64_t i = 0; i < doubles; i++) {
                int64_t d = 10 + next_random(&seed) % 90;
                arrays[a][n++] = d;
                owed += d;
            }
            while (owed > 0) {
                int64_t s = 5 + next_random(&seed) % 5;
                if (s > owed) s = owed;
                arrays[a][n++] = s;
                owed -= s;
            }
        }
        lengths[a] = n;
    }
    int64_t wins = 0, check = 0;
    for (int r = 0; r < 50; r++) {
        for (int a = 0; a < ARRAYS; a++) {
            bool won = can_alice_win(arrays[a], lengths[a]);
            if (won) wins++;
            check = (check * 31 + (won ? lengths[a] : 1000)) % 1000000007;
        }
    }
    printf("20000 arrays, 50 rounds: Alice wins %lld, checksum %lld\n", (long long)wins, (long long)check);
    return 0;
}
