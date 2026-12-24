// LeetCode #3450 bench -- Rust: the star arm
// (one pass, (student, bench) pairs deduplicated
// in a hash set, first occurrences counted per
// bench in a hash map) on 40 random cases from
// the LCG: 4000..8000 records each, student
// 1..5000, bench 1..100. The checksum folds in
// each case's answer. Generation is inside the
// timed region.

use std::collections::{HashMap, HashSet};

fn maximum_students_on_a_single_bench(students: &[Vec<i64>]) -> i64 {
    let mut seen: HashSet<(i64, i64)> = HashSet::new();
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for row in students {
        if seen.insert((row[0], row[1])) {
            *counts.entry(row[1]).or_insert(0) += 1;
        }
    }
    counts.values().copied().max().unwrap_or(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3450;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let n = 4000 + next_random(&mut seed) % 4001;
        let mut students: Vec<Vec<i64>> = Vec::new();
        for _i in 0..n {
            let student = 1 + next_random(&mut seed) % 5000;
            let bench = 1 + next_random(&mut seed) % 100;
            students.push(vec![student, bench]);
        }
        check = (check * 131 + maximum_students_on_a_single_bench(&students)) % 1000000007;
    }
    println!("40 queries: checksum {}", check);
}
