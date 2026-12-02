// LeetCode #3041: Maximize Consecutive Elements in an Array After
// Modification -- the bench twin of chain.kara: the values sorted, then
// for each value a, the run ending at a + 1 by raising it extends the
// run ending at a, and the run ending at a by keeping it extends the
// run ending at a - 1, a + 1 first. Runs kept in a `HashMap`.
use std::collections::HashMap;

fn max_selected_elements(nums: &Vec<i64>) -> i64 {
    let mut sorted = nums.clone();
    sorted.sort();
    let mut run: HashMap<i64, i64> = HashMap::new();
    let mut best = 0;
    for &a in sorted.iter() {
        let raised = run.get(&a).cloned().unwrap_or(0) + 1;
        run.insert(a + 1, raised);
        let kept = run.get(&(a - 1)).cloned().unwrap_or(0) + 1;
        run.insert(a, kept);
        best = best.max(raised).max(kept);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (50, 100000);
    let mut seed = 3041;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..size).map(|_| 1 + next_random(&mut seed) % 150000).collect());
    }
    let mut check: i64 = 0;
    for nums in cases.iter() {
        check = (check * 31 + max_selected_elements(nums)) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, size, check);
}
