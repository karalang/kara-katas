// LeetCode #2932: Maximum Strong Pair XOR I -- the bench's Rust mirror
// (see xor.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_strong_pair_xor(nums: &[i64]) -> i64 {
    let mut best = 0;
    for &x in nums {
        for &y in nums {
            if (x - y).abs() <= x.min(y) {
                best = best.max(x ^ y);
            }
        }
    }
    best
}

fn main() {
    let (count, rounds) = (4000usize, 12i64);
    let mut seed = 2932i64;
    let arrays: Vec<Vec<i64>> = (0..count)
        .map(|_| (0..50).map(|_| 1 + next_random(&mut seed) % 100).collect())
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in &arrays {
            check = (check * 31 + maximum_strong_pair_xor(nums) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 50, {rounds} rounds: checksum {check}");
}
