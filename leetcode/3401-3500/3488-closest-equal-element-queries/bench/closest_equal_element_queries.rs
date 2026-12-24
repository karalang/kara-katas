// LeetCode #3488 bench -- Rust: the star arm (group the
// indices of each value in a HashMap, binary-search the
// queried index inside its group, take the nearer group
// neighbour on the circle) on 50 random instances of
// n = 10000 values in 1..1000 with 10000 queries, from
// the LCG (seed 3488). Generation is inside the timed
// region. The checksum folds in each answer element.

use std::collections::HashMap;

fn solve_queries(nums: &[i64], queries: &[i64]) -> Vec<i64> {
    let n = nums.len() as i64;
    let mut positions: HashMap<i64, Vec<i64>> = HashMap::new();
    for (i, &v) in nums.iter().enumerate() {
        positions.entry(v).or_default().push(i as i64);
    }
    let mut ans: Vec<i64> = Vec::new();
    for &q in queries {
        let group = &positions[&nums[q as usize]];
        if group.len() == 1 {
            ans.push(-1);
        } else {
            let at = group.partition_point(|&p| p < q);
            let prev = group[(at + group.len() - 1) % group.len()];
            let next = group[(at + 1) % group.len()];
            let left = (q - prev + n) % n;
            let right = (next - q + n) % n;
            ans.push(left.min(right));
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3488;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..10000 {
            nums.push(1 + next_random(&mut seed) % 1000);
        }
        let mut queries: Vec<i64> = Vec::new();
        for _i in 0..10000 {
            queries.push(next_random(&mut seed) % 10000);
        }
        for x in solve_queries(&nums, &queries) {
            check = (check * 131 + x) % 1000000007;
        }
    }
    println!("50 random cases: checksum {}", check);
}
