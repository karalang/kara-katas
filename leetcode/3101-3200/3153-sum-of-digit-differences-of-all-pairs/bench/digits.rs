// LeetCode #3153 -- the ★ arm in Rust: a count of each digit seen at each
// position gives each value's share directly.

fn sum_digit_differences(nums: &[i64]) -> i64 {
    let mut seen: Vec<Vec<i64>> = Vec::new();
    let mut total = 0i64;
    for (i, &x) in nums.iter().enumerate() {
        let mut v = x;
        let mut p = 0;
        while v > 0 {
            if p == seen.len() {
                seen.push(vec![0; 10]);
            }
            let d = (v % 10) as usize;
            total += i as i64 - seen[p][d];
            seen[p][d] += 1;
            v /= 10;
            p += 1;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3153i64;
    let cases: Vec<Vec<i64>> = (0..6)
        .map(|c| {
            (0..100000)
                .map(|_| {
                    let mut v = 1 + next_random(&mut seed) % 9;
                    for _ in 1..(9 - c) {
                        v = v * 10 + next_random(&mut seed) % 10;
                    }
                    v
                })
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..5 {
        for nums in cases.iter() {
            check = (check * 31 + sum_digit_differences(nums)) % 1000000007;
        }
    }
    println!("6 arrays of 100000 values, 5 rounds: checksum {}", check);
}
