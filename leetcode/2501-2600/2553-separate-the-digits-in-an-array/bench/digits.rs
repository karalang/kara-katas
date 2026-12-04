// LeetCode #2553: Separate the Digits in an Array -- the ★ arm in Rust,
// benched: each number's digits come off the right with % 10 and / 10,
// gathered in reverse and appended back to front, the same workload as
// digits.kara.

fn separate_digits(nums: &[i64]) -> Vec<i64> {
    let mut out: Vec<i64> = Vec::new();
    let mut part: Vec<i64> = Vec::new();
    for &n in nums.iter() {
        part.clear();
        let mut m = n;
        while m > 0 {
            part.push(m % 10);
            m /= 10;
        }
        for i in (0..part.len()).rev() {
            out.push(part[i]);
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n: i64 = 100000;
    let mut seed = 2553i64;
    let mut nums: Vec<i64> = Vec::new();
    for _ in 0..n {
        nums.push(place(&mut seed, 100000) + 1);
    }
    let mut check: i64 = 0;
    for p in 0..300i64 {
        for _ in 0..1000 {
            let k = place(&mut seed, n) as usize;
            nums[k] = place(&mut seed, 100000) + 1;
        }
        let answer = separate_digits(&nums);
        let len = answer.len() as i64;
        for _ in 0..100 {
            check = (check * 11 + answer[place(&mut seed, len) as usize]) % 1000000007;
        }
        check = (check + len + p) % 1000000007;
    }
    println!("300 passes over {} numbers: checksum {}", n, check);
}
