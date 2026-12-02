// LeetCode #2657: Find the Prefix Common Array of Two Arrays -- the ★ arm
// in Rust, benched: each number counted as it appears in either array,
// the common count grown the second time a number is seen, and the same
// workload as common.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> usize {
    let a = next_random(seed);
    let b = next_random(seed);
    ((a * 32768 + b) % n) as usize
}

fn find_the_prefix_common_array(a: &[i64], b: &[i64]) -> Vec<i64> {
    let n = a.len();
    let mut seen = vec![0i64; n + 1];
    let mut common = 0i64;
    let mut out = Vec::new();
    for i in 0..n {
        for x in [a[i], b[i]] {
            seen[x as usize] += 1;
            if seen[x as usize] == 2 {
                common += 1;
            }
        }
        out.push(common);
    }
    out
}

fn main() {
    let n = 500000i64;
    let mut seed = 2657i64;
    let mut a: Vec<i64> = (1..n + 1).collect();
    let mut b: Vec<i64> = (1..n + 1).collect();
    for i in (1..n as usize).rev() {
        let j = place(&mut seed, i as i64 + 1);
        a.swap(i, j);
        let k = place(&mut seed, i as i64 + 1);
        b.swap(i, k);
    }
    let mut check: i64 = 0;
    for pass in 0..40i64 {
        for _ in 0..1000 {
            let i = place(&mut seed, n);
            let j = place(&mut seed, n);
            a.swap(i, j);
            let k = place(&mut seed, n);
            let l = place(&mut seed, n);
            b.swap(k, l);
        }
        let total: i64 = find_the_prefix_common_array(&a, &b).iter().sum();
        check = (check * 1009 + total + pass) % 1000000007;
    }
    println!("40 passes over two permutations of 500000: checksum {}", check);
}
