// LeetCode #2654: Minimum Number of Operations to Make All Array Elements
// Equal to 1 -- the ★ arm in Rust, benched: with no 1 present, the gcd of
// the stretch from each place carried forward until it reaches 1, and the
// same workload as ones.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn multiple(seed: &mut i64, d: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    d * ((a * 32768 + b) % (1000000 / d) + 1)
}

fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        let r = a % b;
        a = b;
        b = r;
    }
    a
}

fn min_operations(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let ones = nums.iter().filter(|&&v| v == 1).count() as i64;
    if ones > 0 {
        return n - ones;
    }
    let mut best = n + 1;
    for i in 0..nums.len() {
        let mut g = nums[i];
        for j in i + 1..nums.len() {
            g = gcd(g, nums[j]);
            if g == 1 {
                best = best.min((j - i + 1) as i64);
                break;
            }
        }
    }
    if best > n {
        return -1;
    }
    best - 1 + n - 1
}

fn main() {
    let n = 3000usize;
    let mut seed = 2654i64;
    let mut nums: Vec<i64> = (0..n).map(|_| multiple(&mut seed, 30)).collect();
    let mut check: i64 = 0;
    for pass in 0..40i64 {
        for _ in 0..2 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let i = ((a * 32768 + b) % n as i64) as usize;
            let d = [6, 10, 15][(next_random(&mut seed) % 3) as usize];
            nums[i] = multiple(&mut seed, d);
        }
        for _ in 0..2 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let i = ((a * 32768 + b) % n as i64) as usize;
            nums[i] = multiple(&mut seed, 30);
        }
        let answer = min_operations(&nums);
        check = (check * 1009 + answer + 1 + pass) % 1000000007;
    }
    println!("40 passes over 3000 numbers: checksum {}", check);
}
