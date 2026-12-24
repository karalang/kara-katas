// LeetCode #3493 bench -- Rust: the star arm
// (union-find over per-row value sets, each pair
// tested by iterating the smaller set and counting
// members of the larger, stopping at k) on 50
// random instances of n = 100, m = 100, values in
// 1..=100, k = 48 from the LCG (seed 3493). Rows
// hold ~64 distinct values and share ~40, so k = 48
// sits above the typical common count: most pairs
// scan the whole smaller set and only a few
// percent are edges, leaving a nontrivial component
// count per case. Generation is inside the timed
// region. The checksum folds in each answer.

use std::collections::HashSet;

fn find_root(parent: &mut [i64], x: i64) -> i64 {
    if parent[x as usize] == x {
        return x;
    }
    let root = find_root(parent, parent[x as usize]);
    parent[x as usize] = root;
    root
}

fn shares_at_least(sets: &[HashSet<i64>], i: usize, j: usize, k: i64) -> bool {
    let (smaller, larger) = if sets[i].len() <= sets[j].len() {
        (&sets[i], &sets[j])
    } else {
        (&sets[j], &sets[i])
    };
    let mut count = 0;
    for v in smaller.iter() {
        if larger.contains(v) {
            count += 1;
            if count >= k {
                return true;
            }
        }
    }
    false
}

fn number_of_components(properties: &[Vec<i64>], k: i64) -> i64 {
    let n = properties.len();
    let sets: Vec<HashSet<i64>> = properties
        .iter()
        .map(|row| row.iter().copied().collect())
        .collect();
    let mut parent: Vec<i64> = (0..n as i64).collect();
    let mut components = n as i64;
    for i in 0..n {
        for j in i + 1..n {
            if shares_at_least(&sets, i, j, k) {
                let ri = find_root(&mut parent, i as i64);
                let rj = find_root(&mut parent, j as i64);
                if ri != rj {
                    parent[ri as usize] = rj;
                    components -= 1;
                }
            }
        }
    }
    components
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3493;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut properties: Vec<Vec<i64>> = Vec::new();
        for _i in 0..100 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..100 {
                row.push(1 + next_random(&mut seed) % 100);
            }
            properties.push(row);
        }
        check = (check * 131 + number_of_components(&properties, 48)) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
