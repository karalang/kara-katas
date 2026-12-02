// LeetCode #2602: Minimum Operations to Make All Array Elements Equal --
// the ★ arm in Rust, benched: the same sort, prefix sums and binary
// search, and the same workload as equal.kara.

fn min_operations(nums: &[i64], queries: &[i64]) -> Vec<i64> {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let n = sorted.len();
    let mut prefix = vec![0i64; n + 1];
    for i in 0..n {
        prefix[i + 1] = prefix[i] + sorted[i];
    }
    let mut answers = Vec::new();
    for &q in queries {
        let k = sorted.partition_point(|&x| x < q);
        let below = k as i64 * q - prefix[k];
        let above = (prefix[n] - prefix[k]) - (n - k) as i64 * q;
        answers.push(below + above);
    }
    answers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 2602;
    let mut nums: Vec<i64> = (0..100000).map(|_| wide(&mut seed) % 1000000000 + 1).collect();
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for _ in 0..10 {
            let i = (wide(&mut seed) % 100000) as usize;
            nums[i] = wide(&mut seed) % 1000000000 + 1;
        }
        let queries: Vec<i64> = (0..1000).map(|_| wide(&mut seed) % 1000000000 + 1).collect();
        for answer in min_operations(&nums, &queries) {
            check = (check * 31 + answer % 1000000007 + pass) % 1000000007;
        }
    }
    println!("200 passes over 100000 numbers, 1000 queries each: checksum {}", check);
}
