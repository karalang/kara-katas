// LeetCode #2997: Minimum Number of Operations to Make Array XOR Equal
// to K -- the bench twin of flips.kara: the XOR folded with k, and each
// bit still set one flip.

fn min_operations(nums: &[i64], k: i64) -> i64 {
    let mut x = k;
    for &v in nums {
        x ^= v;
    }
    x.count_ones() as i64
}

static mut SEED: i64 = 2997;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (100, 10i64);
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..100000).map(|_| (next_random() * 32768 + next_random()) % 1000001).collect();
        let k = (next_random() * 32768 + next_random()) % 1000001;
        cases.push((nums, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, k) in &cases {
            check = (check * 31 + min_operations(nums, *k) + round) % 1000000007;
        }
    }
    println!("{} lists of 100000 numbers, {} rounds: checksum {}", count, rounds, check);
}
