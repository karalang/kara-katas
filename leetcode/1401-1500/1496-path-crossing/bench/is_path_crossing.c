// LeetCode #1496: Path Crossing -- the bench in C, mirroring
// is_path_crossing.kara: every point the walk reaches kept in a set, here
// an open-addressing hash set of the points packed into 64 bits.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define STEPS 10000
#define SLOTS 32768 /* a power of two above twice the most points */

static uint64_t slots[SLOTS];
static bool used[SLOTS];

static uint64_t mix(uint64_t k) {
    k ^= k >> 33;
    k *= 0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    return k;
}

/* false when the point was already there */
static bool insert(int32_t x, int32_t y) {
    uint64_t key = ((uint64_t)(uint32_t)x << 32) | (uint32_t)y;
    uint64_t i = mix(key) & (SLOTS - 1);
    while (used[i]) {
        if (slots[i] == key) return false;
        i = (i + 1) & (SLOTS - 1);
    }
    used[i] = true;
    slots[i] = key;
    return true;
}

static bool is_path_crossing(const char *path) {
    memset(used, 0, sizeof used);
    int32_t x = 0, y = 0;
    insert(x, y);
    for (const char *p = path; *p; p++) {
        switch (*p) {
        case 'N': y++; break;
        case 'S': y--; break;
        case 'E': x++; break;
        default: x--; break;
        }
        if (!insert(x, y)) return true;
    }
    return false;
}

int main(void) {
    int64_t seed = 1496;
    char steps[STEPS + 1];
    for (int i = 0; i < STEPS; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        steps[i] = seed / 65536 % 2 == 0 ? 'N' : 'E';
    }
    steps[STEPS] = 0;
    int64_t check = 0;
    for (int64_t call = 0; call < 1000; call++) {
        int64_t at = (check + call * 7919) % STEPS;
        char kept = steps[at];
        steps[at] = call % 2 == 0 ? 'S' : 'W';
        char *path = malloc(STEPS + 1);
        memcpy(path, steps, STEPS + 1);
        check = (check * 31 + (is_path_crossing(path) ? 2 : 1) + at) % 1000000007;
        free(path);
        steps[at] = kept;
    }
    printf("1000 calls over 10000 steps: checksum %lld\n", (long long)check);
    return 0;
}
