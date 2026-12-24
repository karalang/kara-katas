// LeetCode #3205 bench -- Rust: the star arm (suffix-maximum
// greedy: one right-to-left pass accumulating the running
// maximum of nums[1..]) on 10000 random arrays from the LCG:
// 800..1200 values in 1..100000. The checksum folds in each
// array's score. Generation is inside the timed region, as in
// every mirror.

fn maximum_array_hopping_score_i(nums: &[i64]) -> i64 {
    let mut best: i64 = 0;
    let mut total: i64 = 0;
    for i in (1..nums.len()).rev() {
        best = best.max(nums[i]);
        total += best;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3205;
    let mut check: i64 = 0;
    for _ in 0..10000 {
        let n = 800 + next_random(&mut seed) % 401;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed) % 100000);
        }
        check = (check * 131 + maximum_array_hopping_score_i(&nums)) % 1000000007;
    }
    println!("10000 random cases: checksum {}", check);
}
