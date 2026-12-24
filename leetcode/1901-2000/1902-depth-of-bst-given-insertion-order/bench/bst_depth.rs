// LeetCode #1902 bench -- Rust: the star arm (predecessor and
// successor depths in a BTreeMap) on 40 rounds of a shuffled
// permutation of 20000 from the LCG.
use std::collections::BTreeMap;
use std::ops::Bound::{Excluded, Unbounded};

fn bst_depth(order: &[i64]) -> i64 {
    let mut depths: BTreeMap<i64, i64> = BTreeMap::new();
    let mut best = 0;
    for &v in order {
        let mut d = 1;
        if let Some((_, &pd)) = depths.range((Unbounded, Excluded(v))).next_back() {
            d = d.max(pd + 1);
        }
        if let Some((_, &sd)) = depths.range(v..).next() {
            d = d.max(sd + 1);
        }
        depths.insert(v, d);
        best = best.max(d);
    }
    best
}

fn main() {
    let mut seed: i64 = 1902;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut check: i64 = 0;
    for _ in 0..40 {
        let mut a: Vec<i64> = (1..=20000).collect();
        let mut i = 19999;
        while i > 0 {
            let j = ((next_random() * 32768 + next_random()) % (i + 1)) as usize;
            a.swap(i as usize, j);
            i -= 1;
        }
        let got = bst_depth(&a);
        check = (check * 131 + got) % 1000000007;
    }
    println!("40 rounds of 20000 shuffled: checksum {}", check);
}
