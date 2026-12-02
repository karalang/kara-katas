// LeetCode #2584: Split the Array to Make Coprime Products -- the ★ arm in
// Rust, benched: the same trial division and sweep and the same workload
// as split.kara.

use std::collections::HashMap;

fn find_valid_split(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut factors: Vec<Vec<i64>> = Vec::new();
    let mut last: HashMap<i64, usize> = HashMap::new();
    for i in 0..n {
        let mut x = nums[i];
        let mut primes: Vec<i64> = Vec::new();
        let mut p = 2;
        while p * p <= x {
            if x % p == 0 {
                primes.push(p);
                while x % p == 0 {
                    x /= p;
                }
            }
            p += 1;
        }
        if x > 1 {
            primes.push(x);
        }
        for &q in &primes {
            last.insert(q, i);
        }
        factors.push(primes);
    }
    let mut reach = 0;
    for i in 0..n - 1 {
        for q in &factors[i] {
            reach = reach.max(last[q]);
        }
        if reach == i {
            return i as i64;
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 2584;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        arrays.push((0..10000).map(|_| wide(&mut seed) % 1000000 + 1).collect());
    }
    let count = arrays.len();
    let mut check: i64 = 0;
    for pass in 0..20i64 {
        for a in 0..count {
            let at = (wide(&mut seed) % 10000) as usize;
            arrays[a][at] = wide(&mut seed) % 1000000 + 1;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + find_valid_split(&arrays[(start + i) % count]) + 1 + pass) % 1000000007;
        }
    }
    println!("20 passes over 4 arrays of 10000 values to 10^6: checksum {}", check);
}
