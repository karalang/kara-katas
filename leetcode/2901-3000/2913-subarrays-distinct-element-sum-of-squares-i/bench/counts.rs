// LeetCode #2913: Subarrays Distinct Element Sum of Squares I -- the
// bench's Rust mirror (see counts.kara).

fn sum_counts(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut total = 0;
    for i in 0..n {
        let mut seen = [false; 101];
        let mut distinct = 0;
        for j in i..n {
            if !seen[nums[j] as usize] {
                seen[nums[j] as usize] = true;
                distinct += 1;
            }
            total += distinct * distinct;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (15000, 2i64, 100);
    let mut seed = 2913i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let top = 1 + next_random(&mut seed) % 100;
        let nums: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % top).collect();
        cases.push(nums);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            let sum = sum_counts(nums);
            total += sum;
            check = (check * 31 + sum + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: sums total {total}, checksum {check}");
}
