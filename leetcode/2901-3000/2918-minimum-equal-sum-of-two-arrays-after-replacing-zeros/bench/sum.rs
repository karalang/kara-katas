// LeetCode #2918: Minimum Equal Sum of Two Arrays After Replacing Zeros
// -- the bench's Rust mirror (see sum.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn min_sum(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut low1 = 0;
    let mut zeros1 = 0;
    for &x in nums1 {
        low1 += x;
        if x == 0 {
            low1 += 1;
            zeros1 += 1;
        }
    }
    let mut low2 = 0;
    let mut zeros2 = 0;
    for &x in nums2 {
        low2 += x;
        if x == 0 {
            low2 += 1;
            zeros2 += 1;
        }
    }
    if low1 < low2 && zeros1 == 0 || low2 < low1 && zeros2 == 0 {
        return -1;
    }
    low1.max(low2)
}

fn random_array(seed: &mut i64, n: usize, zero_odds: i64) -> Vec<i64> {
    (0..n)
        .map(|_| {
            if zero_odds > 0 && next_random(seed) % zero_odds == 0 {
                0
            } else {
                let hi = next_random(seed);
                1 + (hi * 32768 + next_random(seed)) % 1000000
            }
        })
        .collect()
}

fn main() {
    let (count, rounds, n) = (100usize, 10, 100000usize);
    let odds = [2i64, 50, 0];
    let mut seed = 2918i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for c in 0..count {
        let nums1 = random_array(&mut seed, n, odds[c % 3]);
        let nums2 = random_array(&mut seed, n, odds[c / 3 % 3]);
        cases.push((nums1, nums2));
    }
    let mut none = 0;
    let mut check = 0i64;
    for _ in 0..rounds {
        for (nums1, nums2) in &cases {
            let answer = min_sum(nums1, nums2);
            if answer < 0 {
                none += 1;
            }
            check = (check * 31 + answer + 1) % 1000000007;
        }
    }
    println!("{count} pairs of {n}, {rounds} rounds: {none} with no equal sum, checksum {check}");
}
