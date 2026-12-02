// LeetCode #2614: Prime In Diagonal -- the ★ arm in Rust, benched: trial
// division up to the square root for each diagonal number, and the same
// workload as prime.kara.

fn is_prime(x: i64) -> bool {
    if x < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= x {
        if x % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn diagonal_prime(nums: &[Vec<i64>]) -> i64 {
    let n = nums.len();
    let mut best = 0;
    for i in 0..n {
        for x in [nums[i][i], nums[i][n - 1 - i]] {
            if x > best && is_prime(x) {
                best = x;
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let n: i64 = 300;
    let mut seed: i64 = 2614;
    let mut nums: Vec<Vec<i64>> = (0..n).map(|_| (0..n).map(|_| wide(&mut seed) % 4000000 + 1).collect()).collect();
    let mut check: i64 = 0;
    for pass in 0..5000 {
        for _ in 0..10 {
            let i = next_random(&mut seed) % n;
            let j = if next_random(&mut seed) % 2 == 0 { i } else { n - 1 - i };
            nums[i as usize][j as usize] = wide(&mut seed) % 4000000 + 1;
        }
        check = (check * 31 + diagonal_prime(&nums) + pass) % 1000000007;
    }
    println!("5000 passes over a 300 by 300 grid: checksum {}", check);
}
