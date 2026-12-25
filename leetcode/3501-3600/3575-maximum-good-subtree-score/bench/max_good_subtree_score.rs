// Bench for LeetCode #3575: the star arm on
// 40 cases of n = 500, generated in the
// loop from the LCG (seed 3575, continuing
// across cases): each value combines two
// draws as 1 + (hi * 32768 + lo) % 10000,
// then par[i] is one draw modulo i, a
// random recursive tree. Values are capped
// at four digits on purpose: near 10^9
// almost every value has a repeated digit
// or a nine-digit mask, the DP maps stay
// under a dozen entries, and the bench
// would measure generation rather than
// merging; at four digits the maps grow to
// several hundred entries and the small-to-
// large merges do the work. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got %
// 1000000007) % 1000000007 and prints "40
// cases: checksum N".

use std::collections::HashMap;

fn digit_mask(v0: i64) -> i64 {
    let mut v = v0;
    let mut m: i64 = 0;
    while v > 0 {
        let d = v % 10;
        if (m >> d) & 1 == 1 {
            return -1;
        }
        m |= 1 << d;
        v /= 10;
    }
    m
}

fn merge_maps(base: &mut HashMap<i64, i64>,
        other: &HashMap<i64, i64>) {
    let snap: Vec<(i64, i64)> =
        base.iter().map(|(&k, &v)| (k, v)).collect();
    let others: Vec<(i64, i64)> =
        other.iter().map(|(&k, &v)| (k, v)).collect();
    for &(m1, s1) in &snap {
        for &(m2, s2) in &others {
            if m1 & m2 == 0 {
                let nm = m1 | m2;
                let ns = s1 + s2;
                if ns > *base.get(&nm).unwrap_or(&-1) {
                    base.insert(nm, ns);
                }
            }
        }
    }
}

fn dfs(u: usize, vals: &[i64],
        ch: &[Vec<usize>], total: &mut i64)
        -> HashMap<i64, i64> {
    let mut base: HashMap<i64, i64> = HashMap::new();
    base.insert(0, 0);
    let mut have = false;
    for &c in &ch[u] {
        let child = dfs(c, vals, ch, total);
        if !have {
            base = child;
            have = true;
        } else if child.len() > base.len() {
            let small = base;
            base = child;
            merge_maps(&mut base, &small);
        } else {
            merge_maps(&mut base, &child);
        }
    }
    let m = digit_mask(vals[u]);
    if m >= 0 {
        let snap: Vec<(i64, i64)> =
            base.iter().map(|(&k, &v)| (k, v)).collect();
        for &(m1, s1) in &snap {
            if m1 & m == 0 {
                let nm = m1 | m;
                let ns = s1 + vals[u];
                if ns > *base.get(&nm).unwrap_or(&-1) {
                    base.insert(nm, ns);
                }
            }
        }
    }
    let best = *base.values().max().unwrap_or(&0);
    *total = (*total + best) % 1000000007;
    base
}

fn max_good_subtree_score(vals: &[i64],
        par: &[i64]) -> i64 {
    let n = vals.len();
    let mut ch: Vec<Vec<usize>> = vec![Vec::new(); n];
    for i in 1..n {
        ch[par[i] as usize].push(i);
    }
    let mut total: i64 = 0;
    let _root = dfs(0, vals, &ch, &mut total);
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3575;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut vals: Vec<i64> = Vec::new();
        for _i in 0..500 {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            vals.push(1 + (hi * 32768 + lo) % 10000);
        }
        let mut par: Vec<i64> = vec![-1];
        for i in 1..500 {
            par.push(next_random(&mut seed) % i);
        }
        let got = max_good_subtree_score(&vals, &par);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("40 cases: checksum {}", check);
}
