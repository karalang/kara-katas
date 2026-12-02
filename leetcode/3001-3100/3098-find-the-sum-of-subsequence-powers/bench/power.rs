// LeetCode #3098 bench -- the ★ arm's mirror: for each distinct gap d,
// the subsequences of length k with every neighbour at least d apart
// counted by a prefix-summed DP, the power-exactly-d count the
// difference of neighbouring thresholds.

const MOD: i64 = 1000000007;

fn at_least(sorted: &[i64], k: i64, d: i64) -> i64 {
    let n = sorted.len();
    let mut ways = vec![1i64; n];
    for _ in 1..k {
        let mut longer = vec![0i64; n];
        let mut reach = 0;
        let mut prefix = 0;
        for i in 0..n {
            while reach < i && sorted[i] - sorted[reach] >= d {
                prefix = (prefix + ways[reach]) % MOD;
                reach += 1;
            }
            longer[i] = prefix;
        }
        ways = longer;
    }
    ways.iter().fold(0, |acc, w| (acc + w) % MOD)
}

fn sum_of_powers(nums: &[i64], k: i64) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let n = sorted.len();
    let mut gaps: Vec<i64> = Vec::new();
    for i in 0..n {
        for j in i + 1..n {
            gaps.push(sorted[j] - sorted[i]);
        }
    }
    gaps.sort();
    gaps.dedup();
    let mut total = 0;
    let mut above = 0;
    for &d in gaps.iter().rev() {
        let here = at_least(&sorted, k, d);
        total = (total + d % MOD * ((here - above + MOD) % MOD)) % MOD;
        above = here;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (30, 50);
    let mut seed = 3098;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for c in 0..count {
        let nums: Vec<i64> = (0..size)
            .map(|_| {
                let high = next_random(&mut seed);
                let low = next_random(&mut seed);
                (high * 32768 + low) % 200000001 - 100000000
            })
            .collect();
        cases.push((nums, 2 + c as i64));
    }
    let mut check = 0;
    for (nums, k) in cases.iter() {
        check = (check * 31 + sum_of_powers(nums, *k)) % MOD;
    }
    println!("{} arrays of {} values: checksum {}", count, size, check);
}
