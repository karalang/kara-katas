// LeetCode #2908: Minimum Sum of Mountain Triplets I -- the bench's Rust
// mirror (see mountain.kara).

fn minimum_sum(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut best = -1;
    for i in 0..n {
        for j in i + 1..n {
            for k in j + 1..n {
                if nums[i] < nums[j] && nums[k] < nums[j] {
                    let sum = nums[i] + nums[j] + nums[k];
                    if best < 0 || sum < best {
                        best = sum;
                    }
                }
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (5000, 2i64, 50);
    let mut seed = 2908i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let top = 1 + next_random(&mut seed) % 50;
        let nums: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % top).collect();
        cases.push(nums);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            let best = minimum_sum(nums);
            total += best;
            check = (check * 31 + best + 1 + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: sums total {total}, checksum {check}");
}
