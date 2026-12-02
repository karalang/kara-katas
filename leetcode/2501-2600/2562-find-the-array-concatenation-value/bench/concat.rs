// LeetCode #2562 bench, Rust: the ★ arm (two pointers, each pair joined
// by shifting the first left by the last one's digits) over 2000 arrays
// of 999 numbers, 10 passes.

fn shift(x: i64) -> i64 {
    let mut p = 10;
    while p <= x {
        p *= 10;
    }
    p
}

fn find_the_array_conc_val(nums: &[i64]) -> i64 {
    let mut value = 0;
    let (mut i, mut j) = (0usize, nums.len() - 1);
    while i < j {
        value += nums[i] * shift(nums[j]) + nums[j];
        i += 1;
        j -= 1;
    }
    if i == j {
        value += nums[i];
    }
    value
}

fn main() {
    let mut seed: i64 = 2562;
    let mut next_random = move || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut arrays: Vec<Vec<i64>> = (0..2000).map(|_| (0..999).map(|_| next_random() % 10000 + 1).collect()).collect();
    let n = arrays.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for a in arrays.iter_mut() {
            let at = (next_random() % 999) as usize;
            a[at] += pass;
        }
        let start = check % n;
        for i in 0..n {
            let v = find_the_array_conc_val(&arrays[((start + i) % n) as usize]);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    println!("10 passes over 2000 arrays of 999 numbers: checksum {check}");
}
