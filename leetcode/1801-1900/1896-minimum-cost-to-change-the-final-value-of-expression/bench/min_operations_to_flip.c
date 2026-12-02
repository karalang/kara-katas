// LeetCode #1896: Minimum Cost to Change the Final Value of Expression -- the
// bench in C: the same ★ algorithm and workload as min_operations_to_flip.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 20
#define OPERANDS 25000

static char *cases[CASES];
static int64_t lens[CASES];

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static void combine(int64_t v1, int64_t c1, char op, int64_t v2, int64_t c2, int64_t *v, int64_t *c) {
    if (op == '&') {
        if (v1 == 1 && v2 == 1) { *v = 1; *c = min64(c1, c2); }
        else if (v1 == 0 && v2 == 0) { *v = 0; *c = min64(c1, c2) + 1; }
        else { *v = 0; *c = 1; }
    } else {
        if (v1 == 0 && v2 == 0) { *v = 0; *c = min64(c1, c2); }
        else if (v1 == 1 && v2 == 1) { *v = 1; *c = min64(c1, c2) + 1; }
        else { *v = 1; *c = 1; }
    }
}

static int64_t min_operations_to_flip(const char *e, int64_t n) {
    int64_t *vals = malloc(sizeof(int64_t) * (n + 1));
    int64_t *costs = malloc(sizeof(int64_t) * (n + 1));
    char *ops = malloc(n + 1);
    int64_t top = 0;
    vals[0] = -1;
    costs[0] = 0;
    ops[0] = ' ';
    for (int64_t i = 0; i < n; i++) {
        char b = e[i];
        int64_t v, c;
        if (b == '(') {
            top++;
            vals[top] = -1;
            costs[top] = 0;
            ops[top] = ' ';
            continue;
        } else if (b == '&' || b == '|') {
            ops[top] = b;
            continue;
        } else if (b == ')') {
            v = vals[top];
            c = costs[top];
            top--;
        } else {
            v = b == '1' ? 1 : 0;
            c = 1;
        }
        if (vals[top] < 0) {
            vals[top] = v;
            costs[top] = c;
        } else {
            combine(vals[top], costs[top], ops[top], v, c, &vals[top], &costs[top]);
        }
    }
    int64_t answer = costs[0];
    free(vals);
    free(costs);
    free(ops);
    return answer;
}

static int64_t seed = 1896;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < CASES; c++) {
        char *e = malloc(6 * OPERANDS);
        int64_t len = 0, depth = 0;
        for (int64_t i = 0; i < OPERANDS; i++) {
            if (next_random() % 3 == 0) {
                e[len++] = '(';
                depth++;
            }
            e[len++] = next_random() % 2 == 0 ? '0' : '1';
            while (depth > 0 && next_random() % 3 == 0) {
                e[len++] = ')';
                depth--;
            }
            if (i < OPERANDS - 1) e[len++] = next_random() % 2 == 0 ? '&' : '|';
        }
        while (depth-- > 0) e[len++] = ')';
        cases[c] = e;
        lens[c] = len;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + min_operations_to_flip(cases[c], lens[c])) % 1000000007;
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    return 0;
}
