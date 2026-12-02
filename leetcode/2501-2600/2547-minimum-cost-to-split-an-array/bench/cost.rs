// LeetCode #2547 bench, Rust: the ★ arm (the last subarray grown
// leftwards from each end, its trimmed length kept as it grows) over 20
// arrays of 1000 values, 10 passes.

fn min_cost(nums: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let mut best = vec![0i64; n + 1];
    for end in 1..=n {
        let mut seen = vec![0i64; n];
        let mut trimmed = 0;
        let mut least = i64::MAX;
        for start in (0..end).rev() {
            let v = nums[start] as usize;
            seen[v] += 1;
            if seen[v] == 2 {
                trimmed += 2;
            } else if seen[v] > 2 {
                trimmed += 1;
            }
            least = least.min(best[start] + k + trimmed);
        }
        best[end] = least;
    }
    best[n]
}

fn main() {
    let mut seed: i64 = 2547;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let arrays: Vec<Vec<i64>> = (0..20).map(|_| (0..1000).map(|_| next_random() % 200).collect()).collect();
    let n = arrays.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        let k = pass * 3 + 1;
        for i in 0..n {
            let a = min_cost(&arrays[((start + i) % n) as usize], k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    println!("10 passes over 20 arrays of 1000 values: checksum {check}");
}
