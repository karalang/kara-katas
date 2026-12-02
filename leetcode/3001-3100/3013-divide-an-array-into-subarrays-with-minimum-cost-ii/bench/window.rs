// LeetCode #3013: Divide an Array Into Subarrays With Minimum Cost II --
// the bench twin of window.kara: every place after the first ranked by
// (value, place), two Fenwick trees over the ranks counting and summing
// the sliding window, and its k - 1 smallest read by descending a power of
// two at a time.

fn minimum_cost(nums: &[i64], k: i64, dist: i64) -> i64 {
    let n = nums.len();
    let need = k - 1;
    let mut order: Vec<usize> = (1..n).collect();
    order.sort_by_key(|&i| (nums[i], i));
    let m = n - 1;
    let mut rank = vec![0usize; n];
    for (r, &i) in order.iter().enumerate() {
        rank[i] = r + 1;
    }
    let mut count = vec![0i64; m + 1];
    let mut total = vec![0i64; m + 1];
    let mut top = 1;
    while top * 2 <= m {
        top *= 2;
    }
    let mut best = i64::MAX;
    for r in 1..n {
        let mut p = rank[r];
        while p <= m {
            count[p] += 1;
            total[p] += nums[r];
            p += p & p.wrapping_neg();
        }
        let gone = r as i64 - dist - 1;
        if gone >= 1 {
            let g = gone as usize;
            let mut p = rank[g];
            while p <= m {
                count[p] -= 1;
                total[p] -= nums[g];
                p += p & p.wrapping_neg();
            }
        }
        if r as i64 >= need {
            let (mut at, mut left, mut sum) = (0usize, need, 0i64);
            let mut step = top;
            while step > 0 {
                if at + step <= m && count[at + step] <= left {
                    at += step;
                    left -= count[at];
                    sum += total[at];
                }
                step /= 2;
            }
            best = best.min(sum);
        }
    }
    nums[0] + best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (10i64, 100000i64, 2i64);
    let mut seed = 3013;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n)
            .map(|_| {
                let hi = next_random(&mut seed);
                let lo = next_random(&mut seed);
                1 + (hi * 65536 + lo) % 1000000000
            })
            .collect();
        let hi = next_random(&mut seed);
        let lo = next_random(&mut seed);
        let k = 3 + (hi * 65536 + lo) % (n - 2);
        let hi = next_random(&mut seed);
        let lo = next_random(&mut seed);
        let dist = k - 2 + (hi * 65536 + lo) % (n - k + 1);
        cases.push((nums, k, dist));
    }
    let mut check = 0;
    for round in 0..rounds {
        for (nums, k, dist) in &cases {
            check = (check * 31 + minimum_cost(nums, *k, *dist) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, n, rounds, check);
}
