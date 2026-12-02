// LeetCode #3095 bench -- the ★ arm's mirror: a sliding window counting,
// for each of 30 bits, how many of its values hold it.

fn or_of(bits: &[i64; 30]) -> i64 {
    (0..30).filter(|&b| bits[b] > 0).map(|b| 1i64 << b).sum()
}

fn minimum_subarray_length(nums: &[i64], k: i64) -> i64 {
    let mut bits = [0i64; 30];
    let mut best: i64 = -1;
    let mut left = 0usize;
    for right in 0..nums.len() {
        for b in 0..30 {
            bits[b] += (nums[right] >> b) & 1;
        }
        while left <= right && or_of(&bits) >= k {
            let length = (right - left + 1) as i64;
            if best < 0 || length < best {
                best = length;
            }
            for b in 0..30 {
                bits[b] -= (nums[left] >> b) & 1;
            }
            left += 1;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (2usize, 200000usize);
    let mut seed: i64 = 3095;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        // each of 20 bits held with chance 1/16
        let nums: Vec<i64> = (0..size)
            .map(|_| (0..20).filter(|_| next_random(&mut seed) % 16 == 0).map(|b| 1i64 << b).sum())
            .collect();
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for (i, nums) in cases.iter().enumerate() {
        let k = (1i64 << 20) - 1 - 4096 * i as i64;
        check = (check * 31 + minimum_subarray_length(nums, k) + 1) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, size, check);
}
