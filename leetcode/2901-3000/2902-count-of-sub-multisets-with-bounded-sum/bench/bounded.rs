// LeetCode #2902: Count of Sub-Multisets With Bounded Sum -- the bench's
// Rust mirror (see bounded.kara).
use std::collections::BTreeMap;

const MOD: i64 = 1000000007;

fn count_sub_multisets(nums: &[i64], l: i64, r: i64) -> i64 {
    let total: i64 = nums.iter().sum();
    let mut times: BTreeMap<i64, i64> = BTreeMap::new();
    for &x in nums {
        *times.entry(x).or_insert(0) += 1;
    }
    let t = total as usize;
    let mut ways = vec![0i64; t + 1];
    ways[0] = 1;
    for (&v, &c) in times.iter() {
        if v == 0 {
            continue;
        }
        let (v, c) = (v as usize, c as usize);
        let mut next = vec![0i64; t + 1];
        for s in 0..=t {
            let mut running = ways[s];
            if s >= v {
                running += next[s - v];
            }
            if s >= (c + 1) * v {
                running -= ways[s - (c + 1) * v];
            }
            next[s] = (running % MOD + MOD) % MOD;
        }
        ways = next;
    }
    let zeros = *times.get(&0).unwrap_or(&0);
    let mut count = 0;
    let mut s = l;
    while s <= r.min(total) {
        count = (count + ways[s as usize]) % MOD;
        s += 1;
    }
    count * (zeros + 1) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (10, 4, 200);
    let mut seed = 2902i64;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 200).collect();
        let sum: i64 = nums.iter().sum();
        let l = next_random(&mut seed) % (sum / 2);
        let r = l + next_random(&mut seed) % (sum - l + 1);
        cases.push((nums, l, r));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, l, r) in cases.iter() {
            let got = count_sub_multisets(nums, *l, *r);
            total = (total + got) % MOD;
            check = (check * 31 + got + round) % MOD;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: counts total {total}, checksum {check}");
}
