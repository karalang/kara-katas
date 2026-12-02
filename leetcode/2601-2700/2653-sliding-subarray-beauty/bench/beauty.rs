// LeetCode #2653: Sliding Subarray Beauty -- the ★ arm in Rust, benched:
// a count of each value from -50 to -1 kept as the window slides, the
// counts walked up from -50 until x negatives have been passed, and the
// same workload as beauty.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn get_subarray_beauty(nums: &[i64], k: usize, x: i64) -> Vec<i64> {
    let mut count = vec![0i64; 50];
    let mut out = Vec::new();
    for i in 0..nums.len() {
        if nums[i] < 0 {
            count[(nums[i] + 50) as usize] += 1;
        }
        if i >= k && nums[i - k] < 0 {
            count[(nums[i - k] + 50) as usize] -= 1;
        }
        if i + 1 >= k {
            let mut seen = 0;
            let mut beauty = 0;
            for j in 0..50 {
                seen += count[j];
                if seen >= x {
                    beauty = j as i64 - 50;
                    break;
                }
            }
            out.push(beauty);
        }
    }
    out
}

fn main() {
    let n = 100000i64;
    let mut seed = 2653i64;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 101 - 50).collect();
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for _ in 0..100 {
            let hi = next_random(&mut seed);
            let i = ((hi * 32768 + next_random(&mut seed)) % n) as usize;
            nums[i] = next_random(&mut seed) % 101 - 50;
        }
        let x = next_random(&mut seed) % 500 + 1;
        let total: i64 = get_subarray_beauty(&nums, 1000, x).iter().sum();
        check = (check * 1009 - total + pass) % 1000000007;
    }
    println!("200 passes over 100000 numbers: checksum {}", check);
}
