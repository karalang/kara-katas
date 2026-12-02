// LeetCode #2551 bench, Rust: the ★ arm (the neighbour sums sorted, the
// k - 1 largest less the k - 1 smallest) over 5 arrays of 100000
// weights, 10 passes.

fn put_marbles(weights: &[i64], k: i64) -> i64 {
    let mut pairs: Vec<i64> = Vec::new();
    for i in 0..weights.len() - 1 {
        pairs.push(weights[i] + weights[i + 1]);
    }
    pairs.sort();
    let m = pairs.len();
    let mut diff = 0;
    for c in 0..(k - 1) as usize {
        diff += pairs[m - 1 - c] - pairs[c];
    }
    diff
}

fn main() {
    let mut seed: i64 = 2551;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..5 {
        let mut weights = Vec::with_capacity(100000);
        for _ in 0..100000 {
            let a = next_random();
            weights.push((a * 32768 + next_random()) % 1000000000 + 1);
        }
        arrays.push(weights);
    }
    let n = arrays.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        let k = pass * 9973 + 1;
        for i in 0..n {
            let a = put_marbles(&arrays[((start + i) % n) as usize], k);
            check = (check * 31 + a % 1000000007 + pass) % 1000000007;
        }
    }
    println!("10 passes over 5 arrays of 100000 weights: checksum {check}");
}
