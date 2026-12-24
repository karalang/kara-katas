// LeetCode #3522 bench -- C: the star
// arm (direct simulation with a visited
// flag per instruction) on 50 programs of
// n = 100000 instructions each, generated
// from the LCG (seed 3522, one continuous
// stream across programs): per instruction
// one draw r, r % 10 == 0 is a "jump" of
// +1..+3 (1 + (r / 10) % 3), otherwise an
// "add" of (r % 21) - 10 -- so about 90%
// adds and the executed path runs to
// roughly 91000 of the 100000 instructions
// before leaving the array. Generation is
// inside the timed region for every
// implementation; each program's score is
// folded into the checksum.
#include <stdio.h>
#include <string.h>

#define N 100000

static const char *instructions[N];
static long long values[N];
static unsigned char visited[N];

static long long calculate_score(void) {
    memset(visited, 0, sizeof visited);
    long long i = 0;
    long long score = 0;
    while (i >= 0 && i < N && !visited[i]) {
        visited[i] = 1;
        if (strcmp(instructions[i], "add") == 0) {
            score += values[i];
            i += 1;
        } else {
            i += values[i];
        }
    }
    return score;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3522;
    long long check = 0;
    for (int program = 0; program < 50; program++) {
        for (int i = 0; i < N; i++) {
            long long r = next_random(&seed);
            if (r % 10 == 0) {
                instructions[i] = "jump";
                values[i] = 1 + (r / 10) % 3;
            } else {
                instructions[i] = "add";
                values[i] = r % 21 - 10;
            }
        }
        long long got = calculate_score();
        check = (check * 131 + got + 100000)
            % 1000000007LL;
    }
    printf("50 programs: checksum %lld\n", check);
    return 0;
}
