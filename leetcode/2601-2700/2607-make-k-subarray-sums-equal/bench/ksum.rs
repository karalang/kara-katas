// LeetCode #2607: Make K-Subarray Sums Equal -- the ★ arm in Rust,
// benched: the same gcd groups and medians, and the same workload as
// ksum.kara.

fn gcd(a: i64, b: i64) -> i64 {
    let (mut a, mut b) = (a, b);
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a
}

fn make_sub_k_sum_equal(arr: &[i64], k: i64) -> i64 {
    let n = arr.len() as i64;
    let g = gcd(n, k);
    let mut total = 0;
    for start in 0..g {
        let mut group: Vec<i64> = Vec::new();
        let mut i = start;
        while i < n {
            group.push(arr[i as usize]);
            i += g;
        }
        group.sort();
        let median = group[group.len() / 2];
        for &x in &group {
            total += (x - median).abs();
        }
    }
    total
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
    let mut seed = 2607i64;
    let mut arr: Vec<i64> = (0..100000).map(|_| wide(&mut seed) % 1000000000 + 1).collect();
    let mut check = 0i64;
    for pass in 0..200i64 {
        for _ in 0..10 {
            let i = (next_random(&mut seed) % 100000) as usize;
            arr[i] = wide(&mut seed) % 1000000000 + 1;
        }
        let k = wide(&mut seed) % 100000 + 1;
        check = (check * 31 + make_sub_k_sum_equal(&arr, k) % 1000000007 + pass) % 1000000007;
    }
    println!("200 passes over 100000 numbers: checksum {}", check);
}
