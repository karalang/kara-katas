// LeetCode #3507 bench -- Rust: the star arm
// (while not is_sorted, merge the leftmost
// minimum-sum adjacent pair found by
// min_by_key over the pair indices, and
// remove the right element) on 6000 random
// cases of 50 values in -1000..=1000 from the
// LCG (seed 3507). Generation is inside the
// timed region. The checksum folds in each
// answer.

fn minimum_pair_removal(nums: &[i64]) -> i64 {
    let mut a: Vec<i64> = nums.to_vec();
    let mut ops: i64 = 0;
    while !a.is_sorted() {
        let i = (0..a.len() - 1)
            .min_by_key(|&i| a[i] + a[i + 1])
            .unwrap();
        a[i] = a[i] + a[i + 1];
        a.remove(i + 1);
        ops += 1;
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3507;
    let mut check: i64 = 0;
    for _case in 0..6000 {
        let nums: Vec<i64> = (0..50)
            .map(|_| -1000 + next_random(&mut seed) % 2001)
            .collect();
        let got = minimum_pair_removal(&nums);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("6000 random cases: checksum {}", check);
}
