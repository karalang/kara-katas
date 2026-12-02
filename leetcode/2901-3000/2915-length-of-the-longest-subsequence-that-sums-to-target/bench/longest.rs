// LeetCode #2915: Length of the Longest Subsequence That Sums to Target
// -- the bench's Rust mirror (see longest.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn length_of_longest_subsequence(nums: &[i64], target: i64) -> i64 {
    let t = target as usize;
    let mut best = vec![-1i64; t + 1];
    best[0] = 0;
    for &x in nums {
        let x = x as usize;
        for s in (x..t + 1).rev() {
            if best[s - x] >= 0 {
                best[s] = best[s].max(best[s - x] + 1);
            }
        }
    }
    best[t]
}

fn main() {
    let (count, rounds, n) = (40, 5, 1000);
    let mut seed = 2915i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let top = 1 + next_random(&mut seed) % 200;
        let nums: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % top).collect();
        let target = 500 + next_random(&mut seed) % 501;
        cases.push((nums, target));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, target) in &cases {
            let longest = length_of_longest_subsequence(nums, *target);
            total += longest;
            check = (check * 31 + longest + 1 + round) % 1000000007;
        }
    }
    println!("{count} cases of {n} numbers, {rounds} rounds: lengths total {total}, checksum {check}");
}
