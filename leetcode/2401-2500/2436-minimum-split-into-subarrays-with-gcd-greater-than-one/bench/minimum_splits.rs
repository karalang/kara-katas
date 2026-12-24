// LeetCode #2436 bench -- Rust: the star arm (greedy, cut as
// late as possible) on 2000 random cases from the LCG:
// 1..1000 elements each, values 2..32769 (the LCG output
// range, capped at 10^9).

fn gcd(a: i64, b: i64) -> i64 {
    let mut x = a;
    let mut y = b;
    while y != 0 {
        let r = x % y;
        x = y;
        y = r;
    }
    x
}

fn minimum_splits(nums: &[i64]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let mut parts = 1;
    let mut g = nums[0];
    if g == 1 {
        return -1;
    }
    for &x in &nums[1..] {
        let h = gcd(g, x);
        if h == 1 {
            if x == 1 {
                return -1;
            }
            parts += 1;
            g = x;
        } else {
            g = h;
        }
    }
    parts
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2436;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 1 + next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(2 + next_random(&mut seed) % 999999999);
        }
        let got = minimum_splits(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
