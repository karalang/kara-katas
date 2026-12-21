// LeetCode #1452 bench -- Rust: HashSet + is_subset, same workload.
// Companies are integer ids here; the Kara bench uses "c<id>" strings.
use std::collections::HashSet;
fn people_indexes(favorite: &[Vec<i64>]) -> Vec<i64> {
    let sets: Vec<HashSet<i64>> = favorite.iter().map(|l| l.iter().copied().collect()).collect();
    let mut out = Vec::new();
    for i in 0..favorite.len() {
        if !(0..favorite.len()).any(|j| i != j && sets[i].is_subset(&sets[j])) {
            out.push(i as i64);
        }
    }
    out
}
fn main() {
    let mut seed: i64 = 1452;
    let mut next = move || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut check: i64 = 0;
    for _ in 0..50 {
        let mut people: Vec<Vec<i64>> = Vec::new();
        for _ in 0..1000 {
            let size = 1 + next() % 8;
            let mut list: Vec<i64> = Vec::new();
            for _ in 0..size {
                let id = next() % 100;
                if !list.contains(&id) {
                    list.push(id);
                }
            }
            people.push(list);
        }
        for idx in people_indexes(&people) {
            check = (check * 131 + idx + 1) % 1000000007;
        }
        check = (check * 131 + 7) % 1000000007;
    }
    println!("50 rounds of 1000 people: checksum {}", check);
}
