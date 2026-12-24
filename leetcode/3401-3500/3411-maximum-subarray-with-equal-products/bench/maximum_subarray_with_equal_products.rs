// LeetCode #3411 bench -- Rust: the star arm (sliding
// window over pairwise-coprime subarrays, prime-factor
// counts for 2, 3, 5, 7, answer floored at min(n, 2))
// on 400 queries from the LCG, each of length 10000
// with values in 1..10. The checksum folds in each
// answer.

fn max_length(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let mut counts = [0i64; 8];
    let mut bad = 0;
    let mut left = 0i64;
    let mut ans = 0;
    for right in 0..n {
        for p in [2, 3, 5, 7] {
            if nums[right as usize] % p == 0 {
                counts[p as usize] += 1;
                if counts[p as usize] == 2 {
                    bad += 1;
                }
            }
        }
        while bad > 0 {
            for p in [2, 3, 5, 7] {
                if nums[left as usize] % p == 0 {
                    if counts[p as usize] == 2 {
                        bad -= 1;
                    }
                    counts[p as usize] -= 1;
                }
            }
            left += 1;
        }
        ans = ans.max(right - left + 1);
    }
    ans.max(n.min(2))
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3411;
    let mut check: i64 = 0;
    for _ in 0..400 {
        let nums: Vec<i64> = (0..10000)
            .map(|_| 1 + next_random(&mut seed) % 10)
            .collect();
        check = (check * 131 + max_length(&nums)) % 1000000007;
    }
    println!("400 queries: checksum {}", check);
}
