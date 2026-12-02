// LeetCode #2980: Check if Bitwise OR Has Trailing Zeros -- the bench twin
// of zeros.kara: two or more even numbers, counted until the second.

fn has_trailing_zeros(nums: &Vec<i64>) -> bool {
    let mut even = 0;
    for &x in nums {
        if x % 2 == 0 {
            even += 1;
            if even == 2 {
                return true;
            }
        }
    }
    false
}

static mut SEED: i64 = 2980;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (100000, 20i64);
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..100).map(|_| {
            let half = next_random() % 50;
            if next_random() % 50 == 0 { 2 * half + 2 } else { 2 * half + 1 }
        }).collect());
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + if has_trailing_zeros(nums) { 2 } else { 1 } + round) % 1000000007;
        }
    }
    println!("{} lists of 100 numbers, {} rounds: checksum {}", count, rounds, check);
}
