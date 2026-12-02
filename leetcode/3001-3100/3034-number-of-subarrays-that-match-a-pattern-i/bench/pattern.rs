// LeetCode #3034: Number of Subarrays That Match a Pattern I -- the
// bench twin of pattern.kara: every start tried, and each step of the
// pattern checked against the step between the two heights it covers,
// stopping at the first mismatch.
fn count_matching_subarrays(nums: &Vec<i64>, pattern: &Vec<i64>) -> i64 {
    let (n, m) = (nums.len(), pattern.len());
    let mut count = 0;
    for i in 0..n - m {
        let mut matches = true;
        for k in 0..m {
            let (a, b) = (nums[i + k], nums[i + k + 1]);
            let fits = if pattern[k] == 1 { b > a } else if pattern[k] == 0 { b == a } else { b < a };
            if !fits {
                matches = false;
                break;
            }
        }
        if matches {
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
    let (count, size, rounds) = (100000, 100, 5i64);
    let mut seed = 3034;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size).map(|_| 1 + next_random(&mut seed) % 3).collect();
        let m = 1 + next_random(&mut seed) % 6;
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
