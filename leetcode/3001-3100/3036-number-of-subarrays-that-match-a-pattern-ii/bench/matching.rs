// LeetCode #3036: Number of Subarrays That Match a Pattern II -- the
// bench twin of matching.kara: Knuth-Morris-Pratt over the signs of the
// steps, the pattern's failure table built once, the matched length
// falling back through it on a mismatch.
fn count_matching_subarrays(nums: &Vec<i64>, pattern: &Vec<i64>) -> i64 {
    let m = pattern.len();
    let mut fail = vec![0usize; m];
    let mut k = 0;
    for i in 1..m {
        while k > 0 && pattern[i] != pattern[k] {
            k = fail[k - 1];
        }
        if pattern[i] == pattern[k] {
            k += 1;
        }
        fail[i] = k;
    }
    let mut count = 0;
    k = 0;
    for i in 1..nums.len() {
        let sign = (nums[i] - nums[i - 1]).signum();
        while k > 0 && (k == m || sign != pattern[k]) {
            k = fail[k - 1];
        }
        if sign == pattern[k] {
            k += 1;
        }
        if k == m {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (10, 1000000, 10i64);
    let mut seed = 3036;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size).map(|_| 1 + next_random(&mut seed) % 3).collect();
        let m = 3 + next_random(&mut seed) % 8;
        let pattern: Vec<i64> = (0..m).map(|_| next_random(&mut seed) % 3 - 1).collect();
        cases.push((nums, pattern));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, pattern) in cases.iter() {
            check = (check * 31 + count_matching_subarrays(nums, pattern) + round) % 1000000007;
        }
    }
    println!("{} cases of {} heights, {} rounds: checksum {}", count, size, rounds, check);
}
