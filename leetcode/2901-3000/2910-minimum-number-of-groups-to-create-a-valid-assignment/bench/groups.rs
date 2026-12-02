// LeetCode #2910: Minimum Number of Groups to Create a Valid Assignment
// -- the bench's Rust mirror (see groups.kara).
use std::collections::HashMap;

fn min_groups_for_valid_assignment(balls: &[i64]) -> i64 {
    let mut count: HashMap<i64, i64> = HashMap::new();
    for &b in balls {
        *count.entry(b).or_insert(0) += 1;
    }
    let smallest = count.values().copied().min().unwrap_or(0);
    'next: for k in (1..smallest + 1).rev() {
        let mut groups = 0;
        for &f in count.values() {
            let g = (f + k) / (k + 1);
            if g * k > f {
                continue 'next;
            }
            groups += g;
        }
        return groups;
    }
    0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (100, 3i64, 100000);
    let mut seed = 2910i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let values = 1 + next_random(&mut seed) % 1000;
        let balls: Vec<i64> = (0..n)
            .map(|_| {
                let r = next_random(&mut seed) % values;
                (r * r / values) * 7919 % 1000000000 + 1
            })
            .collect();
        cases.push(balls);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for balls in cases.iter() {
            let groups = min_groups_for_valid_assignment(balls);
            total += groups;
            check = (check * 31 + groups + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: groups total {total}, checksum {check}");
}
