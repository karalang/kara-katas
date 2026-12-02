// LeetCode #3077 bench -- the ★ arm: one pass, for every j the best
// strength with the jth subarray ending at the current value and ending
// anywhere so far.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_strength(nums: &[i64], k: i64) -> i64 {
    let none = i64::MIN / 2;
    let mut open = vec![none; (k + 1) as usize];
    let mut best = vec![none; (k + 1) as usize];
    best[0] = 0;
    for x in nums.iter() {
        for j in (1..=k).rev() {
            let weight = if j % 2 == 1 { k - j + 1 } else { j - k - 1 };
            let ju = j as usize;
            open[ju] = open[ju].max(best[ju - 1]) + weight * *x;
            best[ju] = best[ju].max(open[ju]);
        }
    }
    best[k as usize]
}

fn main() {
    let (count, size, k, rounds) = (10, 10000, 99, 2);
    let mut seed = 3077;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..size {
            let magnitude = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000001;
            nums.push(if next_random(&mut seed) % 2 == 0 { magnitude } else { -magnitude });
        }
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + maximum_strength(nums, k) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} cases of {} values with k = {}, {} rounds: checksum {}", count, size, k, rounds, check);
}
