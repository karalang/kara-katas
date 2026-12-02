// LeetCode #3097 bench -- the ★ arm's mirror: the ORs of every subarray
// ending at j kept in place, the walk left stopping at the first that
// already holds the new value's bits.

fn minimum_subarray_length(nums: &[i64], k: i64) -> i64 {
    let mut ors = nums.to_vec();
    let mut best: i64 = -1;
    for j in 0..ors.len() {
        let x = ors[j];
        if x >= k {
            return 1;
        }
        let mut i = j;
        while i > 0 {
            i -= 1;
            if ors[i] | x == ors[i] {
                break;
            }
            ors[i] |= x;
            let length = (j - i + 1) as i64;
            if ors[i] >= k && (best < 0 || length < best) {
                best = length;
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (8, 200000);
    let mut seed = 3097;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        // one of 30 bits in each value, and a second with chance 1/4
        let mut nums: Vec<i64> = Vec::with_capacity(size);
        for _ in 0..size {
            let mut v = 1i64 << (next_random(&mut seed) % 30);
            if next_random(&mut seed) % 4 == 0 {
                v |= 1 << (next_random(&mut seed) % 30);
            }
            nums.push(v);
        }
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for (i, nums) in cases.iter().enumerate() {
        let k = (1i64 << 30) - 1 - 1000 * i as i64;
        check = (check * 31 + minimum_subarray_length(nums, k) + 1) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, size, check);
}
