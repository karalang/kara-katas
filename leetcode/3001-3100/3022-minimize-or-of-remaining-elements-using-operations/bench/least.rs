// LeetCode #3022: Minimize OR of Remaining Elements Using Operations --
// the bench twin of least.kara: bit by bit from the top, a bit kept out
// of the answer when the runs that clear every bit kept out need at
// most k merges.
fn min_or_after_operations(nums: &[i64], k: i64) -> i64 {
    let mut answer = 0;
    let mut out = 0;
    for bit in (0..30).rev() {
        let trial = out | 1 << bit;
        let mut merges = 0;
        let mut run = -1;
        for &x in nums {
            run = run & x & trial;
            if run != 0 {
                merges += 1;
            } else {
                run = -1;
            }
        }
        if merges > k {
            answer |= 1 << bit;
        } else {
            out = trial;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20, 100000, 5i64);
    let mut seed = 3022;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| { let hi = next_random(&mut seed); let lo = next_random(&mut seed); (hi << 15 | lo) % (1 << 30) }).collect();
        let k = next_random(&mut seed) % n as i64;
        cases.push((nums, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, k) in cases.iter() {
            check = (check * 31 + min_or_after_operations(nums, *k) + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, n, rounds, check);
}
