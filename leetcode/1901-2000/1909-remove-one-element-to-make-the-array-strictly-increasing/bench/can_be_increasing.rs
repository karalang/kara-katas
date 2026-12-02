// LeetCode #1909: Remove One Element to Make the Array Strictly Increasing --
// the bench in Rust: the ★ arm over 1000000 calls, as can_be_increasing.kara.

fn can_be_increasing(nums: &Vec<i64>) -> bool {
    let mut dropped = false;
    let mut last = nums[0];
    for i in 1..nums.len() {
        if nums[i] > last {
            last = nums[i];
            continue;
        }
        if dropped {
            return false;
        }
        dropped = true;
        if i < 2 || nums[i] > nums[i - 2] {
            last = nums[i];
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1909;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let mut nums: Vec<i64> = (1..1001).collect();
        let at = next_random(&mut seed) % 1000;
        nums[at as usize] = 1 + next_random(&mut seed) % 1000;
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for i in 0..1000000i64 {
        let k = (check + i) % 20;
        check = (check * 31 + if can_be_increasing(&lists[k as usize]) { 2 } else { 1 }) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
