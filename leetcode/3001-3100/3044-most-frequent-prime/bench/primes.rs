// LeetCode #3044 -- the bench twin of primes.kara in Rust.
use std::collections::HashMap;

fn is_prime(x: i64) -> bool {
    if x < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= x {
        if x % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn most_frequent_prime(mat: &[Vec<i64>]) -> i64 {
    let m = mat.len() as i64;
    let n = mat[0].len() as i64;
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for i in 0..m {
        for j in 0..n {
            for di in -1..=1 {
                for dj in -1..=1 {
                    if di == 0 && dj == 0 {
                        continue;
                    }
                    let mut value = mat[i as usize][j as usize];
                    let mut r = i + di;
                    let mut c = j + dj;
                    while r >= 0 && r < m && c >= 0 && c < n {
                        value = value * 10 + mat[r as usize][c as usize];
                        if value > 10 && is_prime(value) {
                            *counts.entry(value).or_insert(0) += 1;
                        }
                        r += di;
                        c += dj;
                    }
                }
            }
        }
    }
    let mut best = -1;
    let mut most = 0;
    for (&p, &count) in counts.iter() {
        if count > most || (count == most && p > best) {
            best = p;
            most = count;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (4000, 6, 5);
    let mut seed = 3044;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut mat = Vec::new();
        for _ in 0..size {
            let mut row = Vec::new();
            for _ in 0..size {
                row.push(1 + next_random(&mut seed) % 9);
            }
            mat.push(row);
        }
        cases.push(mat);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for mat in cases.iter() {
            check = (check * 31 + most_frequent_prime(mat) + 1 + round) % 1000000007;
        }
    }
    println!("{} grids of {} by {}, {} rounds: checksum {}", count, size, size, rounds, check);
}
