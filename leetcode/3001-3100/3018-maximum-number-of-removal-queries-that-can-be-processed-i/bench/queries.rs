// LeetCode #3018: Maximum Number of Removal Queries That Can Be
// Processed I -- the bench twin of queries.kara: best[i][j], the most
// queries answered with nums[i..=j] left, each from one more value on
// either side, and the last value left answering one more.
fn maximum_processable_queries(nums: &[i64], queries: &[i64]) -> i64 {
    let (n, m) = (nums.len(), queries.len());
    let answers = |done: usize, value: i64| if done < m && value >= queries[done] { done + 1 } else { done };
    let mut best = vec![vec![0usize; n]; n];
    for i in 0..n {
        for j in (i..n).rev() {
            let mut here = 0;
            if i > 0 {
                here = here.max(answers(best[i - 1][j], nums[i - 1]));
            }
            if j + 1 < n {
                here = here.max(answers(best[i][j + 1], nums[j + 1]));
            }
            best[i][j] = here;
        }
    }
    (0..n).map(|i| answers(best[i][i], nums[i])).max().unwrap() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20, 1000, 5i64);
    let mut seed = 3018;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % 1000).collect();
        let queries: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % 1000).collect();
        cases.push((nums, queries));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, queries) in cases.iter() {
            check = (check * 31 + maximum_processable_queries(nums, queries) + round) % 1000000007;
        }
    }
    println!("{} cases of {} values and {} queries, {} rounds: checksum {}", count, n, n, rounds, check);
}
