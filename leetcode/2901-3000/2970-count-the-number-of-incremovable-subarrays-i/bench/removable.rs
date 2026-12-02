// LeetCode #2970: Count the Number of Incremovable Subarrays I -- Rust
// mirror of removable.kara (★): every subarray tried, and the numbers
// left around it read in order to see that each is above the one before.

fn incremovable_subarray_count(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut count = 0;
    for i in 0..n {
        for j in i..n {
            let mut last = 0;
            let mut rising = true;
            for t in 0..n {
                if t >= i && t <= j {
                    continue;
                }
                if nums[t] <= last {
                    rising = false;
                    break;
                }
                last = nums[t];
            }
            if rising {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (2000, 3i64);
    let mut seed = 2970i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut v: Vec<i64> = Vec::new();
        let mut x = 0;
        for _ in 0..50 {
            x += 1 + next_random(&mut seed) % 2;
            v.push(x);
        }
        let at = (next_random(&mut seed) % 50) as usize;
        v[at] = (v[at] - 3).max(1);
        cases.push(v);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + incremovable_subarray_count(nums) + round) % 1000000007;
        }
    }
    println!("{count} lists of 50 numbers, {rounds} rounds: checksum {check}");
}
