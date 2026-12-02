// LeetCode #2598: Smallest Missing Non-negative Integer After Operations
// -- the ★ arm in Rust, benched: the same walk and the same workload as
// mex.kara.

fn find_smallest_integer(nums: &[i64], value: i64) -> i64 {
    let mut count = vec![0i64; value as usize];
    for &x in nums {
        count[x.rem_euclid(value) as usize] += 1;
    }
    let mut m = 0;
    while count[(m % value) as usize] > 0 {
        count[(m % value) as usize] -= 1;
        m += 1;
    }
    m
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    hi * 32768 + lo
}

fn main() {
    let mut seed = 2598;
    let mut nums: Vec<i64> = (0..100000).map(|_| wide(&mut seed) % 2000000001 - 1000000000).collect();
    let mut check: i64 = 0;
    for pass in 0..1500i64 {
        for _ in 0..100 {
            let i = (wide(&mut seed) % 100000) as usize;
            nums[i] = wide(&mut seed) % 2000000001 - 1000000000;
        }
        let value = next_random(&mut seed) % 1000 + 1;
        check = (check * 31 + find_smallest_integer(&nums, value) + pass) % 1000000007;
    }
    println!("1500 passes over 100000 numbers: checksum {}", check);
}
