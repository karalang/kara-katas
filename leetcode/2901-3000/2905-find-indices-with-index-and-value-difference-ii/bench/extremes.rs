// LeetCode #2905: Find Indices With Index and Value Difference II -- the
// bench's Rust mirror (see extremes.kara).

fn find_indices(nums: &[i64], index_difference: usize, value_difference: i64) -> [i64; 2] {
    let (mut low, mut high) = (0, 0);
    for j in index_difference..nums.len() {
        let i = j - index_difference;
        if nums[i] < nums[low] {
            low = i;
        }
        if nums[i] > nums[high] {
            high = i;
        }
        if nums[j] - nums[low] >= value_difference {
            return [low as i64, j as i64];
        }
        if nums[high] - nums[j] >= value_difference {
            return [high as i64, j as i64];
        }
    }
    [-1, -1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (200, 5, 100000i64);
    let mut seed = 2905i64;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n)
            .map(|_| {
                let a = next_random(&mut seed);
                (a * 32768 + next_random(&mut seed)) % 1000000000
            })
            .collect();
        let d = next_random(&mut seed) % n;
        let v = 999980000 + next_random(&mut seed) % 20001;
        cases.push((nums, d, v));
    }
    let mut found = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, d, v) in cases.iter() {
            let pair = find_indices(nums, *d as usize, *v);
            if pair[0] >= 0 {
                found += 1;
            }
            check = (check * 31 + (pair[0] + 1) * 100003 + pair[1] + 1 + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: {found} pairs found, checksum {check}");
}
