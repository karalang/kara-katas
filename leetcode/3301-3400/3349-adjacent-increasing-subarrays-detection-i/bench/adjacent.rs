// LeetCode #3349 -- the bench in Rust, the ★ arm: run lengths `up[i]` of
// the strictly increasing run ending at `i`, and two adjacent subarrays
// of length `k`, the first ending at `i`, when `up[i]` and `up[i + k]`
// reach `k`.

fn has_increasing_subarrays(nums: &Vec<i64>, k: i64) -> bool {
    let n = nums.len() as i64;
    let mut up = vec![1i64; n as usize];
    for i in 1..n as usize {
        if nums[i] > nums[i - 1] {
            up[i] = up[i - 1] + 1;
        }
    }
    for i in k - 1..n - k {
        if up[i as usize] >= k && up[(i + k) as usize] >= k {
            return true;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 14000 arrays of 100 values, the constraints' most, all drawn before
    // any is answered, rising in steps 1 time in 1 to 6; each asked for
    // every k from 1 to 50
    let mut seed: i64 = 3349;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..14000 {
        let rise = 1 + next_random(&mut seed) % 6;
        let mut nums: Vec<i64> = vec![next_random(&mut seed) % 21 - 10];
        for i in 1..100 {
            let step = if next_random(&mut seed) % rise == 0 { -(next_random(&mut seed) % 10) } else { 1 + next_random(&mut seed) % 10 };
            nums.push(nums[i - 1] + step);
        }
        arrays.push(nums);
    }
    let mut yes = 0;
    let mut check: i64 = 0;
    for nums in &arrays {
        for k in 1..51 {
            let found = has_increasing_subarrays(nums, k);
            if found {
                yes += 1;
            }
            check = (check * 3 + if found { 2 } else { 1 }) % 1000000007;
        }
    }
    println!("{} arrays of 100 values, every k: {} true, checksum {}", arrays.len(), yes, check);
}
