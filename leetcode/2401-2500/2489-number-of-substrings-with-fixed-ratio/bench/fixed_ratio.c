/* LeetCode #2489 bench -- C: the star arm (prefix balance
   counted in a hash table) on 400 random cases from the
   LCG: 1..10000 bits each, then a ratio from the five-pair
   table. The string lives in a fixed buffer and the table
   is a fixed open-addressing array cleared per case, where
   the others allocate per case. */
#include <stdio.h>
#include <string.h>

#define TABLE_SIZE 32768

static long long table_key[TABLE_SIZE];
static long long table_count[TABLE_SIZE];
static unsigned char table_used[TABLE_SIZE];

static long long *table_slot(long long key) {
    unsigned long long h = (unsigned long long)key * 0x9e3779b97f4a7c15ULL;
    long long i = (long long)(h >> 49) & (TABLE_SIZE - 1);
    while (table_used[i] && table_key[i] != key) {
        i = (i + 1) & (TABLE_SIZE - 1);
    }
    if (!table_used[i]) {
        table_used[i] = 1;
        table_key[i] = key;
        table_count[i] = 0;
    }
    return &table_count[i];
}

static long long fixed_ratio(const char *s, long long n,
                             long long num1, long long num2) {
    memset(table_used, 0, sizeof table_used);
    *table_slot(0) = 1;
    long long balance = 0;
    long long count = 0;
    for (long long i = 0; i < n; i++) {
        balance += (s[i] == '0') ? num2 : -num1;
        long long *slot = table_slot(balance);
        count += *slot;
        *slot += 1;
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static const long long ratios[5][2] = {
        {1, 1}, {1, 2}, {2, 1}, {2, 3}, {3, 2}};
    long long seed = 2489;
    long long check = 0;
    for (int c = 0; c < 400; c++) {
        long long n = 1 + next_random(&seed) % 10000;
        char s[10000];
        for (long long i = 0; i < n; i++) {
            s[i] = (char)('0' + next_random(&seed) % 2);
        }
        long long idx = next_random(&seed) % 5;
        long long got = fixed_ratio(s, n, ratios[idx][0], ratios[idx][1]);
        check = (check * 131 + got) % 1000000007;
    }
    printf("400 random cases: checksum %lld\n", check);
    return 0;
}
