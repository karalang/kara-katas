// LeetCode #3312 -- the bench, in Rust, the same as gcd.kara: pairs
// counted by their gcd from the top down, m(m - 1)/2 pairs among the m
// multiples of g less those already counted at 2g, 3g, ...; running
// totals over g, and each query answered by a `partition_point`.

fn gcd_values(nums: &Vec<i64>, queries: &Vec<i64>) -> Vec<i64> {
    let top = *nums.iter().max().unwrap() as usize;
    let mut count = vec![0i64; top + 1];
    for &x in nums.iter() {
        count[x as usize] += 1;
    }
    let mut exact = vec![0i64; top + 1];
    for g in (1..top + 1).rev() {
        let m: i64 = (g..top + 1).step_by(g).map(|k| count[k]).sum();
        let above: i64 = (2 * g..top + 1).step_by(g).map(|k| exact[k]).sum();
        exact[g] = m * (m - 1) / 2 - above;
    }
    let mut upto = vec![0i64; top + 1];
    for g in 1..top + 1 {
        upto[g] = upto[g - 1] + exact[g];
    }
    queries.iter().map(|&q| upto.partition_point(|&t| t <= q) as i64).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 30 arrays of 100000 numbers from 1 to 50000, the constraints' most,
    // each with 100000 queries over all its pairs, all drawn before any
    // is answered
    let n = 100000i64;
    let pairs = n * (n - 1) / 2;
    let mut seed = 3312i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..30 {
        let nums: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % 50000).collect();
        let queries: Vec<i64> = (0..n)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                let c = next_random(&mut seed);
                ((a * 32768 + b) * 32768 + c) % pairs
            })
            .collect();
        cases.push((nums, queries));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (nums, queries) in cases.iter() {
        for &x in gcd_values(nums, queries).iter() {
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("{} arrays of {} numbers: sum {}, checksum {}", cases.len(), n, total, check);
}
