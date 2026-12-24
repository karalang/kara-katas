// LeetCode #3450 bench -- C: the star arm (one
// pass, (student, bench) pairs deduplicated in a
// hash set, first occurrences counted per bench)
// on 40 random cases from the LCG: 4000..8000
// records each, student 1..5000, bench 1..100.
// The checksum folds in each case's answer.
// Generation is inside the timed region. Records
// live in one flat malloc'd buffer of pairs,
// reused across cases; the pair set is a fixed
// open-addressing table (capacity 16384, over
// twice the largest case) keyed by
// bench * 2^32 + student, and per-bench counts
// are a small array indexed by bench id, which
// the workload bounds to 1..100.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CAP 16384

static long long maximum_students(const long long *students, long long n,
                                  unsigned long long *table) {
    memset(table, 0, CAP * sizeof(unsigned long long));
    long long counts[101] = {0};
    long long ans = 0;
    for (long long i = 0; i < n; i++) {
        long long student = students[2 * i];
        long long bench = students[2 * i + 1];
        unsigned long long key =
            ((unsigned long long)bench << 32) | (unsigned long long)student;
        unsigned long long slot =
            (key * 11400714819323198485ULL) >> (64 - 14);
        while (table[slot] != 0 && table[slot] != key)
            slot = (slot + 1) & (CAP - 1);
        if (table[slot] == 0) {
            table[slot] = key;
            counts[bench]++;
            if (counts[bench] > ans) ans = counts[bench];
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3450;
    long long check = 0;
    long long *students = malloc(8000 * 2 * sizeof(long long));
    unsigned long long *table = malloc(CAP * sizeof(unsigned long long));
    for (int c = 0; c < 40; c++) {
        long long n = 4000 + next_random(&seed) % 4001;
        for (long long i = 0; i < n; i++) {
            students[2 * i] = 1 + next_random(&seed) % 5000;
            students[2 * i + 1] = 1 + next_random(&seed) % 100;
        }
        check = (check * 131 + maximum_students(students, n, table)) %
                1000000007LL;
    }
    free(table);
    free(students);
    printf("40 queries: checksum %lld\n", check);
    return 0;
}
