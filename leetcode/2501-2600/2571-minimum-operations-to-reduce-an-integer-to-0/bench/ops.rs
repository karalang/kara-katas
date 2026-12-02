// LeetCode #2571: Minimum Operations to Reduce an Integer to 0 -- the ★
// arm's greedy from the lowest bit, benched; mirrors ops.kara.

fn min_operations(n: i64) -> i64 {
    let mut n = n;
    let mut ops = 0;
    while n > 0 {
        if n & 1 == 0 {
            n >>= 1;
        } else if n & 3 == 3 {
            n += 1;
            ops += 1;
        } else {
            n -= 1;
            ops += 1;
        }
    }
    ops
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
    let mut seed = 2571;
    let mut nums: Vec<i64> = (0..300000).map(|_| wide(&mut seed) % 100000 + 1).collect();
    let count = nums.len();
    let mut check: i64 = 0;
    for pass in 0..20i64 {
        for _ in 0..1000 {
            let at = (wide(&mut seed) % count as i64) as usize;
            nums[at] = wide(&mut seed) % 100000 + 1;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + min_operations(nums[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("20 passes over 300000 numbers to 10^5: checksum {}", check);
}
