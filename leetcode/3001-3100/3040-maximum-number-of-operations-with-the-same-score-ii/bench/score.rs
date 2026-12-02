// LeetCode #3040: Maximum Number of Operations With the Same Score II
// -- the bench twin of score.kara: for each of the three scores the
// first operation can have, a table over every remaining stretch
// nums[i..j), filled from the short stretches up.
fn max_operations(nums: &Vec<i64>) -> i64 {
    let n = nums.len();
    let scores = [nums[0] + nums[1], nums[n - 2] + nums[n - 1], nums[0] + nums[n - 1]];
    let mut best = 0;
    for &score in scores.iter() {
        let mut most: Vec<Vec<i64>> = vec![vec![0; n + 1]; n + 1];
        for len in 2..n + 1 {
            for i in 0..n - len + 1 {
                let j = i + len;
                let mut here = 0;
                if nums[i] + nums[i + 1] == score {
                    here = here.max(1 + most[i + 2][j]);
                }
                if nums[j - 2] + nums[j - 1] == score {
                    here = here.max(1 + most[i][j - 2]);
                }
                if nums[i] + nums[j - 1] == score {
                    here = here.max(1 + most[i + 1][j - 1]);
                }
                most[i][j] = here;
            }
        }
        best = best.max(most[0][n]);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (10, 2000);
    let mut seed = 3040;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..size).map(|_| 1 + next_random(&mut seed) % 3).collect());
    }
    let mut check: i64 = 0;
    for nums in cases.iter() {
        check = (check * 31 + max_operations(nums)) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, size, check);
}
