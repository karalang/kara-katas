// LeetCode #1923: Longest Common Subpath -- bench: the ★ arm over 20
// inputs of 4 paths of 25000 cities built once, 30 calls

use std::collections::HashSet;

const BASE1: i64 = 100003;
const MOD1: i64 = 1000000007;
const BASE2: i64 = 100019;
const MOD2: i64 = 998244353;

fn window_keys(path: &[i64], len: usize) -> Vec<i64> {
    let mut keys = Vec::new();
    let (mut h1, mut h2) = (0i64, 0i64);
    let (mut top1, mut top2) = (1i64, 1i64);
    for _ in 0..len {
        top1 = top1 * BASE1 % MOD1;
        top2 = top2 * BASE2 % MOD2;
    }
    for i in 0..path.len() {
        h1 = (h1 * BASE1 + path[i] + 1) % MOD1;
        h2 = (h2 * BASE2 + path[i] + 1) % MOD2;
        if i >= len {
            h1 = ((h1 - (path[i - len] + 1) * top1) % MOD1 + MOD1) % MOD1;
            h2 = ((h2 - (path[i - len] + 1) * top2) % MOD2 + MOD2) % MOD2;
        }
        if i + 1 >= len {
            keys.push(h1 * MOD2 + h2);
        }
    }
    keys
}

fn shared(paths: &[Vec<i64>], len: usize) -> bool {
    let mut common: HashSet<i64> = window_keys(&paths[0], len).into_iter().collect();
    for p in 1..paths.len() {
        let mut next = HashSet::new();
        for key in window_keys(&paths[p], len) {
            if common.contains(&key) {
                next.insert(key);
            }
        }
        common = next;
        if common.is_empty() {
            return false;
        }
    }
    true
}

fn longest_common_subpath(_n: i64, paths: &[Vec<i64>]) -> i64 {
    let mut low = 0;
    let mut high = paths.iter().map(|p| p.len()).min().unwrap();
    while low < high {
        let mid = (low + high + 1) / 2;
        if shared(paths, mid) {
            low = mid;
        } else {
            high = mid - 1;
        }
    }
    low as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn walk(seed: &mut i64, len: i64, low: i64, count: i64) -> Vec<i64> {
    let mut p = Vec::new();
    let mut city = next_random(seed) % count;
    for _ in 0..len {
        p.push(low + city);
        city = (city + 1 + next_random(seed) % (count - 1)) % count;
    }
    p
}

fn input(seed: &mut i64) -> Vec<Vec<i64>> {
    let planted = 100 + next_random(seed) % 2000;
    let stretch = walk(seed, planted, 50000, 50000);
    let mut paths = Vec::new();
    for _ in 0..4 {
        let mut p = walk(seed, 25000, 0, 50000);
        let at = next_random(seed) % (25000 - planted);
        for k in 0..planted {
            p[(at + k) as usize] = stretch[k as usize];
        }
        paths.push(p);
    }
    paths
}

fn main() {
    let mut seed = 1923;
    let mut inputs: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..20 {
        inputs.push(input(&mut seed));
    }
    let mut check: i64 = 0;
    for i in 0..30i64 {
        let got = longest_common_subpath(100000, &inputs[((check + i) % 20) as usize]);
        check = (check * 31 + got) % 1000000007;
    }
    println!("30 calls: checksum {}", check);
}
