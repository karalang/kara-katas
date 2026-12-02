// LeetCode #2919: Minimum Increment Operations to Make Array Beautiful
// -- the bench's Rust mirror (see increments.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    (hi * 32768 + next_random(seed)) % 1000000001
}

fn min_increment_operations(nums: &[i64], k: i64) -> i64 {
    let (mut a, mut b, mut c) = (0i64, 0i64, 0i64);
    for &x in nums {
        let next = (k - x).max(0) + a.min(b).min(c);
        a = b;
        b = c;
        c = next;
    }
    a.min(b).min(c)
}

fn main() {
    let (count, rounds, n) = (60, 10i64, 100000);
    let mut seed = 2919i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| draw(&mut seed)).collect();
        let k = draw(&mut seed);
        cases.push((nums, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, k) in &cases {
            check = (check * 31 + min_increment_operations(nums, *k) + round) % 1000000007;
        }
    }
    println!("{count} arrays of {n}, {rounds} rounds: checksum {check}");
}
