// LeetCode #1773: Count Items Matching a Rule -- the bench in C, mirroring
// count_matches.kara: the rule's key picking a field's place and the
// matching items counted.
#include <stdio.h>
#include <string.h>

static int count_matches(char items[][3][4], int n, const char *rule_key, const char *rule_value) {
    int field = strcmp(rule_key, "type") == 0 ? 0 : strcmp(rule_key, "color") == 0 ? 1 : 2;
    int count = 0;
    for (int i = 0; i < n; i++)
        if (strcmp(items[i][field], rule_value) == 0) count++;
    return count;
}

static long long seed = 1773;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void random_word(char *s) {
    long long n = 1 + next_random() % 3;
    for (long long i = 0; i < n; i++) s[i] = (char)(97 + next_random() % 3);
    s[n] = 0;
}

int main(void) {
    static char items[10000][3][4];
    for (int i = 0; i < 10000; i++)
        for (int f = 0; f < 3; f++) random_word(items[i][f]);
    const char *keys[3] = {"type", "color", "name"};
    long long check = 0;
    char value[4];
    for (long long call = 0; call < 6000; call++) {
        int field = (int)((check + call) % 3);
        strcpy(value, items[(check + call * 7919) % 10000][field]);
        check = (check * 31 + count_matches(items, 10000, keys[field], value)) % 1000000007;
    }
    printf("6000 calls over 10000 items: checksum %lld\n", check);
    return 0;
}
