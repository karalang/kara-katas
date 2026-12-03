// LeetCode #3264 -- the operations as stated: k times, scan for the
// smallest value, the first one on a tie, and multiply it. O(n k)

fn get_final_state(nums: &[i64], k: i64, multiplier: i64) -> Vec<i64> {
    let mut state = nums.to_vec();
    for _ in 0..k {
        let mut smallest = 0;
        for i in 1..state.len() {
            if state[i] < state[smallest] {
                smallest = i;
            }
        }
        state[smallest] *= multiplier;
    }
    state
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 80000 arrays of 100 values from 1 to 100, the constraints' most,
    // each with k = 10 and a multiplier from 1 to 5, all drawn before any
    // is answered
    let mut seed = 3264;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..80000 {
        let nums: Vec<i64> = (0..100).map(|_| 1 + next_random(&mut seed) % 100).collect();
        cases.push((nums, 1 + next_random(&mut seed) % 5));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (nums, multiplier) in &cases {
        for x in get_final_state(nums, 10, *multiplier) {
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("80000 arrays of 100 values, k = 10: value sum {}, checksum {}", total, check);
}
