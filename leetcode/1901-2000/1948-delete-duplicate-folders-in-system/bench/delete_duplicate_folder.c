// LeetCode #1948 bench: ten random trees of 5000 folders named from three
// letters drawn once as path lists, then 100 calls of the ★ arm, each on
// the list the checksum so far picks; the folders left and their names
// counted into the checksum.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char **names;   // the subfolders' names, kept sorted
    int *kids;      // their indexes, in the same order
    int len, cap;
} Folder;

typedef struct {
    char ***paths;  // each path an array of names
    int *depths;
    int len;
} Paths;

static void push_child(Folder *f, int pos, char *name, int kid) {
    if (f->len == f->cap) {
        f->cap = f->cap ? f->cap * 2 : 2;
        f->names = realloc(f->names, f->cap * sizeof(char *));
        f->kids = realloc(f->kids, f->cap * sizeof(int));
    }
    memmove(f->names + pos + 1, f->names + pos, (f->len - pos) * sizeof(char *));
    memmove(f->kids + pos + 1, f->kids + pos, (f->len - pos) * sizeof(int));
    f->names[pos] = name;
    f->kids[pos] = kid;
    f->len++;
}

static uint64_t hash(const char *s) {
    uint64_t h = 1469598103934665603ULL;
    for (; *s; s++) h = (h ^ (unsigned char)*s) * 1099511628211ULL;
    return h;
}

// the folders as a trie in one array, index 0 the root, each folder's
// subfolders kept sorted by name; each folder's signature built bottom up,
// as a subfolder comes after its parent; folders whose signature another
// shares deleted with everything under them. The answer's paths are
// fresh arrays of names the caller frees.
static Paths delete_duplicate_folder(Paths in) {
    int cap = 16, n = 1;
    Folder *f = calloc(cap, sizeof(Folder));
    for (int p = 0; p < in.len; p++) {
        int at = 0;
        for (int d = 0; d < in.depths[p]; d++) {
            char *name = in.paths[p][d];
            int lo = 0, hi = f[at].len;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (strcmp(f[at].names[mid], name) < 0) lo = mid + 1; else hi = mid;
            }
            if (lo < f[at].len && strcmp(f[at].names[lo], name) == 0) {
                at = f[at].kids[lo];
            } else {
                if (n == cap) {
                    f = realloc(f, 2 * cap * sizeof(Folder));
                    memset(f + cap, 0, cap * sizeof(Folder));
                    cap *= 2;
                }
                push_child(&f[at], lo, name, n);
                at = n++;
            }
        }
    }
    char **sig = malloc(n * sizeof(char *));
    size_t *slen = malloc(n * sizeof(size_t));
    for (int u = n - 1; u >= 0; u--) {
        size_t len = 0;
        for (int k = 0; k < f[u].len; k++) len += strlen(f[u].names[k]) + 2 + slen[f[u].kids[k]];
        char *s = malloc(len + 1), *w = s;
        for (int k = 0; k < f[u].len; k++) {
            size_t nl = strlen(f[u].names[k]);
            memcpy(w, f[u].names[k], nl); w += nl;
            *w++ = '(';
            memcpy(w, sig[f[u].kids[k]], slen[f[u].kids[k]]); w += slen[f[u].kids[k]];
            *w++ = ')';
        }
        *w = 0;
        sig[u] = s;
        slen[u] = len;
    }
    // the signatures counted in an open-addressing table
    int tcap = 1;
    while (tcap < 2 * n) tcap <<= 1;
    char **tkey = calloc(tcap, sizeof(char *));
    int *tcount = calloc(tcap, sizeof(int));
    int *seen = malloc(n * sizeof(int));
    for (int u = 1; u < n; u++) {
        if (!slen[u]) continue;
        size_t i = hash(sig[u]) & (tcap - 1);
        while (tkey[i] && strcmp(tkey[i], sig[u]) != 0) i = (i + 1) & (tcap - 1);
        tkey[i] = sig[u];
        tcount[i]++;
    }
    for (int u = 1; u < n; u++) {
        seen[u] = 0;
        if (!slen[u]) continue;
        size_t i = hash(sig[u]) & (tcap - 1);
        while (strcmp(tkey[i], sig[u]) != 0) i = (i + 1) & (tcap - 1);
        seen[u] = tcount[i];
    }
    Paths out = {malloc(n * sizeof(char **)), malloc(n * sizeof(int)), 0};
    int *stack = malloc(n * sizeof(int));
    int *at_path = malloc(n * sizeof(int));  // each stacked folder's path in `out`, -1 for the root
    int top = 0;
    stack[top] = 0; at_path[top] = -1; top++;
    while (top > 0) {
        top--;
        int u = stack[top], pi = at_path[top];
        int depth = pi < 0 ? 0 : out.depths[pi];
        for (int k = 0; k < f[u].len; k++) {
            int v = f[u].kids[k];
            if (!slen[v] || seen[v] < 2) {
                char **longer = malloc((depth + 1) * sizeof(char *));
                if (depth) memcpy(longer, out.paths[pi], depth * sizeof(char *));
                longer[depth] = f[u].names[k];
                out.paths[out.len] = longer;
                out.depths[out.len] = depth + 1;
                stack[top] = v; at_path[top] = out.len; top++;
                out.len++;
            }
        }
    }
    for (int u = 0; u < n; u++) { free(sig[u]); free(f[u].names); free(f[u].kids); }
    free(f); free(sig); free(slen); free(tkey); free(tcount); free(seen); free(stack); free(at_path);
    return out;
}

static int64_t seed = 1948;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char letter_names[3][2] = {"a", "b", "c"};

static Paths random_paths(int size, int letters) {
    Paths p = {malloc((size + 1) * sizeof(char **)), malloc((size + 1) * sizeof(int)), 1};
    int64_t *taken = calloc(size + 1, sizeof(int64_t));
    p.paths[0] = NULL; p.depths[0] = 0;
    while (p.len < size + 1) {
        int parent = (int)(next_random() % p.len);
        int64_t start = next_random() % letters;
        for (int k = 0; k < letters; k++) {
            int letter = (int)((start + k) % letters);
            if ((taken[parent] & (1 << letter)) == 0) {
                taken[parent] |= 1 << letter;
                int d = p.depths[parent];
                char **path = malloc((d + 1) * sizeof(char *));
                if (d) memcpy(path, p.paths[parent], d * sizeof(char *));
                path[d] = letter_names[letter];
                p.paths[p.len] = path; p.depths[p.len] = d + 1; p.len++;
                break;
            }
        }
    }
    free(taken);
    p.paths++; p.depths++; p.len--;   // the root's empty path dropped
    return p;
}

int main(void) {
    Paths sets[10];
    for (int i = 0; i < 10; i++) sets[i] = random_paths(5000, 3);
    int64_t check = 0;
    for (int c = 0; c < 100; c++) {
        Paths left = delete_duplicate_folder(sets[check % 10]);
        int64_t names = 0;
        for (int i = 0; i < left.len; i++) { names += left.depths[i]; free(left.paths[i]); }
        check = (check * 31 + (int64_t)left.len * 7 + names) % 1000000007;
        free(left.paths); free(left.depths);
    }
    printf("100 calls: checksum %lld\n", (long long)check);
    return 0;
}
