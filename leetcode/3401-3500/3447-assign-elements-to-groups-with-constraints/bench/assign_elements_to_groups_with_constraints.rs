// LeetCode #3447 bench -- Rust: the star arm
// (sieve over group sizes: each distinct element
// value claims its still-unclaimed multiples, in
// index order) on 16 random cases from the LCG:
// 40000 groups of 1..100000 and 40000 elements of
// 2..100000 (never 1, so the sieve never exits
// early). The checksum folds in each assigned
// index + 1. Generation is inside the timed
// region.

use std::collections::HashSet;

fn assign_elements(groups: &[i64], elements: &[i64]) -> Vec<i64> {
    let biggest = groups.iter().map(|g| g.abs()).max().unwrap_or(0);
    let mut best: Vec<i64> = vec![-1; (biggest + 1) as usize];
    let mut seen: HashSet<i64> = HashSet::new();
    let mut first_positive: i64 = -1;
    for (j, &x) in elements.iter().enumerate() {
        if x >= 1 {
            if first_positive < 0 {
                first_positive = j as i64;
            }
            if x <= biggest && seen.insert(x) {
                let mut y = x;
                while y <= biggest {
                    if best[y as usize] < 0 {
                        best[y as usize] = j as i64;
                    }
                    y += x;
                }
                if x == 1 {
                    break;
                }
            }
        }
    }
    best[0] = first_positive;
    groups.iter().map(|g| best[g.abs() as usize]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3447;
    let mut check: i64 = 0;
    for _case in 0..16 {
        let mut groups: Vec<i64> = Vec::new();
        for _i in 0..40000 {
            groups.push(1 + next_random(&mut seed) % 100000);
        }
        let mut elements: Vec<i64> = Vec::new();
        for _j in 0..40000 {
            elements.push(2 + next_random(&mut seed) % 99999);
        }
        let ans = assign_elements(&groups, &elements);
        for x in ans.iter() {
            check = (check * 131 + *x + 1) % 1000000007;
        }
    }
    println!("16 queries: checksum {}", check);
}
