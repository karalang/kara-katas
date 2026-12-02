// LeetCode #3010: Divide an Array Into Subarrays With Minimum Cost I --
// the bench twin of cost.kara: nums[0] and the two smallest values after
// it, kept in one pass as the smallest and the runner-up.

fn minimum_cost(nums: &[i64]) -> i64 {
    let mut smallest = i64::MAX;
    let mut runner_up = i64::MAX;
    for &x in &nums[1..] {
        if x < smallest {
            runner_up = smallest;
            smallest = x;
        } else if x < runner_up {
            runner_up = x;
        }
    }
    nums[0] + smallest + runner_up
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200000i64, 10i64);
    let mut seed = 3010;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..50).map(|_| 1 + next_random(&mut seed) % 50).collect());
    }
    let mut check = 0;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + minimum_cost(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of 50 values, {} rounds: checksum {}", count, rounds, check);
}
