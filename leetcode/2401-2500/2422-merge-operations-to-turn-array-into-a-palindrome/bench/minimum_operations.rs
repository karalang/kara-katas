// LeetCode #2422 bench -- Rust: the star arm (two pointers
// carrying segment sums) on 2000 random cases from the LCG:
// 1..1000 elements each, values 1..32768 (the LCG output
// range, capped at 10^6).

fn minimum_operations(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n == 0 {
        return 0;
    }
    let mut i = 0;
    let mut j = n - 1;
    let mut left = nums[i];
    let mut right = nums[j];
    let mut ops = 0;
    while i < j {
        if left == right {
            i += 1;
            j -= 1;
            if i <= j {
                left = nums[i];
                right = nums[j];
            }
        } else if left < right {
            i += 1;
            left += nums[i];
            ops += 1;
        } else {
            j -= 1;
            right += nums[j];
            ops += 1;
        }
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2422;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 1 + next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed) % 1000000);
        }
        let got = minimum_operations(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
