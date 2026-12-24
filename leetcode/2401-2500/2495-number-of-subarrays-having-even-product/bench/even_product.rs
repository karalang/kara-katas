// LeetCode #2495 bench -- Rust: the star arm (total subarrays
// minus the all-odd runs) on 100 random cases from the LCG:
// 1..32768 elements each, values 1..32768 (the LCG output
// range, shifted by one).

fn even_product(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let mut odd_subarrays: i64 = 0;
    let mut run: i64 = 0;
    for &x in nums {
        if x % 2 != 0 {
            run += 1;
        } else {
            odd_subarrays += run * (run + 1) / 2;
            run = 0;
        }
    }
    odd_subarrays += run * (run + 1) / 2;
    n * (n + 1) / 2 - odd_subarrays
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2495;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed));
        }
        let got = even_product(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
