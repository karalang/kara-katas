// Bench for LeetCode #3590: the star arm on
// 10 cases of n = q = 20000, generated in
// the loop. For case c and node i >= 1,
// par[i] = ((i * 2654435761 + c * 40503) /
// 65536) % i -- a hash-shaped tree about 13
// deep on average, so the small-to-large
// merging moves sets through many levels --
// vals[i] = (i * 37 + c * 101) % 100001, and
// query i is [u, k] with u = (i * 104729 +
// c * 7919) % 20000 and k = 1 + (i * 31 + c)
// % 8. Generation is inside the timed region
// for every implementation. The sink folds
// every answer as check = (check * 131 +
// (got + 1) % 1000000007) % 1000000007 and
// prints "10 cases: checksum N".

use std::collections::BTreeSet;

fn kth_smallest_path_xor_sum(
    par: &[i64],
    vals: &[i64],
    queries: &[Vec<i64>],
) -> Vec<i64> {
    let n = par.len();
    let mut ans = vec![-1i64; queries.len()];
    if n == 0 {
        return ans;
    }
    let mut children: Vec<Vec<usize>> =
        vec![Vec::new(); n];
    for i in 1..n {
        children[par[i] as usize].push(i);
    }
    let mut queries_at: Vec<Vec<(i64, usize)>> =
        vec![Vec::new(); n];
    for (qi, query) in queries.iter().enumerate() {
        queries_at[query[0] as usize]
            .push((query[1], qi));
    }
    let mut pref = vec![0i64; n];
    pref[0] = vals[0];
    let mut order: Vec<usize> = Vec::new();
    let mut stack: Vec<usize> = vec![0];
    while let Some(u) = stack.pop() {
        order.push(u);
        for &child in &children[u] {
            pref[child] = pref[u] ^ vals[child];
            stack.push(child);
        }
    }
    let mut sets: Vec<BTreeSet<i64>> =
        (0..n).map(|_| BTreeSet::new()).collect();
    for &u in order.iter().rev() {
        let mut big: Option<usize> = None;
        let mut big_size: i64 = -1;
        for &child in &children[u] {
            if sets[child].len() as i64 > big_size {
                big_size = sets[child].len() as i64;
                big = Some(child);
            }
        }
        if let Some(big) = big {
            sets.swap(u, big);
        }
        sets[u].insert(pref[u]);
        for &child in &children[u] {
            if Some(child) != big {
                let elems: Vec<i64> =
                    sets[child].iter().copied().collect();
                for x in elems {
                    sets[u].insert(x);
                }
                sets[child] = BTreeSet::new();
            }
        }
        if !queries_at[u].is_empty() {
            let mut qs = queries_at[u].clone();
            qs.sort();
            let mut qi = 0usize;
            let mut rank: i64 = 0;
            for &x in sets[u].iter() {
                rank += 1;
                while qi < qs.len() && qs[qi].0 == rank {
                    ans[qs[qi].1] = x;
                    qi += 1;
                }
            }
        }
    }
    ans
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..10i64 {
        let mut par: Vec<i64> = vec![-1];
        let mut vals: Vec<i64> =
            vec![(c * 101) % 100001];
        for i in 1..20000i64 {
            par.push(((i * 2654435761
                + c * 40503) / 65536) % i);
            vals.push((i * 37 + c * 101) % 100001);
        }
        let mut queries: Vec<Vec<i64>> = Vec::new();
        for i in 0..20000i64 {
            queries.push(vec![
                (i * 104729 + c * 7919) % 20000,
                1 + (i * 31 + c) % 8,
            ]);
        }
        let ans =
            kth_smallest_path_xor_sum(&par, &vals, &queries);
        for a in ans {
            check = (check * 131
                + (a + 1) % 1000000007)
                % 1000000007;
        }
    }
    println!("10 cases: checksum {}", check);
}
