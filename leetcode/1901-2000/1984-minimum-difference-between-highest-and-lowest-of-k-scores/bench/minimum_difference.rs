// LeetCode #1984 bench: ten arrays of 1000 scores from 0 to 10^5 drawn
// once; then 20000 calls of the ★ arm, each on the array and with the k
// the checksum so far picks.

fn minimum_difference(nums: &[i64], k: usize) -> i64 {
    // the scores sorted; the k closest scores are then some run of k in a
    // row, and the run's spread is its last less its first, so the least
    // over every start
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut best = i64::MAX;
    for i in 0..sorted.len() - k + 1 {
        best = best.min(sorted[i + k - 1] - sorted[i]);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1984;
    let mut sets: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..1000 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            nums.push((a * 32768 + b) % 100001);
        }
        sets.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let k = (1 + check % 1000) as usize;
        check = (check * 31 + minimum_difference(&sets[(check % 10) as usize], k) + 1) % 1000000007;
    }
    println!("20000 calls: checksum {}", check);
}
