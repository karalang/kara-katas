// LeetCode #2540 bench, Rust: the ★ arm (two pointers, the smaller value
// passed) over 40 pairs of sorted arrays of 100001 values, 10 passes.

fn get_common(a: &[i64], b: &[i64]) -> i64 {
    let (mut i, mut j) = (0, 0);
    while i < a.len() && j < b.len() {
        if a[i] == b[j] {
            return a[i];
        }
        if a[i] < b[j] {
            i += 1;
        } else {
            j += 1;
        }
    }
    -1
}

fn main() {
    let mut seed: i64 = 2540;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..40 {
        let mut a = Vec::new();
        let mut b = Vec::new();
        for _ in 0..100000 {
            let x = next_random();
            a.push((x * 32768 + next_random()) % 500000000 * 2 + 2);
            let y = next_random();
            b.push((y * 32768 + next_random()) % 500000000 * 2 + 1);
        }
        let z = next_random();
        let shared = (z * 32768 + next_random()) % 1000000000 + 1;
        a.push(shared);
        b.push(shared);
        a.sort();
        b.sort();
        cases.push((a, b));
    }
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = (check % 40) as usize;
        for i in 0..40 {
            let (a, b) = &cases[(start + i) % 40];
            check = (check * 131 + get_common(a, b) + pass) % 1000000007;
        }
    }
    println!("10 passes over 40 pairs of 100001 values: checksum {}", check);
}
