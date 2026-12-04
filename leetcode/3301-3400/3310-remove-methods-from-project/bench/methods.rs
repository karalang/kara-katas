// LeetCode #3310 -- the bench, in Rust, the same as methods.kara:
// breadth-first from k over the invocations marks the suspicious
// methods; a call into them from outside keeps everything, otherwise
// the rest remain.

use std::collections::{HashSet, VecDeque};

fn remaining_methods(n: i64, k: i64, invocations: &Vec<Vec<i64>>) -> Vec<i64> {
    let mut calls: Vec<Vec<i64>> = vec![Vec::new(); n as usize];
    for edge in invocations.iter() {
        calls[edge[0] as usize].push(edge[1]);
    }
    let mut suspicious = vec![false; n as usize];
    suspicious[k as usize] = true;
    let mut queue: VecDeque<i64> = VecDeque::new();
    queue.push_back(k);
    while let Some(m) = queue.pop_front() {
        for &next in calls[m as usize].iter() {
            if !suspicious[next as usize] {
                suspicious[next as usize] = true;
                queue.push_back(next);
            }
        }
    }
    for edge in invocations.iter() {
        if !suspicious[edge[0] as usize] && suspicious[edge[1] as usize] {
            return (0..n).collect();
        }
    }
    (0..n).filter(|&m| !suspicious[m as usize]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 6 projects of 100000 methods, the constraints' most, in groups of 8
    // that call only forward within the group, with 100000 distinct
    // invocations, each asked about 8 methods k; all drawn before any is
    // answered
    let n = 100000i64;
    let mut seed = 3310i64;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<i64>)> = Vec::new();
    for _ in 0..6 {
        let mut invocations: Vec<Vec<i64>> = Vec::new();
        let mut seen: HashSet<i64> = HashSet::new();
        while (invocations.len() as i64) < n {
            let group = next_random(&mut seed) % (n / 8);
            let a = group * 8 + next_random(&mut seed) % 8;
            let b = group * 8 + next_random(&mut seed) % 8;
            if a < b && !seen.contains(&(a * n + b)) {
                seen.insert(a * n + b);
                invocations.push(vec![a, b]);
            }
        }
        let ks: Vec<i64> = (0..8).map(|_| next_random(&mut seed) % n).collect();
        cases.push((invocations, ks));
    }
    let mut count = 0i64;
    let mut check = 0i64;
    for (invocations, ks) in cases.iter() {
        for &k in ks.iter() {
            let left = remaining_methods(n, k, invocations);
            let total: i64 = left.iter().sum();
            count += left.len() as i64;
            check = (check * 31 + left.len() as i64 + total % 1000000007) % 1000000007;
        }
    }
    println!("{} projects of {} methods, 8 questions each: {} methods left, checksum {}", cases.len(), n, count, check);
}
