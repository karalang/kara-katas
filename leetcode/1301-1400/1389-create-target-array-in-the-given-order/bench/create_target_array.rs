// LeetCode #1389 bench -- Rust: the ★ arm: each value put in at its index
// with `Vec::insert`, which moves the values after it up one.

fn create_target_array(nums: &[i32], index: &[i32]) -> Vec<i32> {
    let mut target: Vec<i32> = Vec::new();
    for i in 0..nums.len() {
        target.insert(index[i] as usize, nums[i]);
    }
    target
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 100;
    let mut seed: i64 = 1389;
    let mut nums: Vec<i32> = Vec::new();
    let mut index: Vec<i32> = Vec::new();
    for i in 0..n {
        nums.push((next_random(&mut seed) % 101) as i32);
        index.push((next_random(&mut seed) % (i + 1)) as i32);
    }
    let mut check: i64 = 0;
    for _ in 0..400000 {
        seed = (seed + check) % 2147483648;
        let i = next_random(&mut seed) % n;
        nums[i as usize] = (next_random(&mut seed) % 101) as i32;
        index[i as usize] = (next_random(&mut seed) % (i + 1)) as i32;
        let target = create_target_array(&nums, &index);
        check = (check * 131 + target[i as usize] as i64 + 7 * target[(n - 1 - i) as usize] as i64) % 1000000007;
    }
    println!("400000 rounds over 100 values: checksum {}", check);
}
