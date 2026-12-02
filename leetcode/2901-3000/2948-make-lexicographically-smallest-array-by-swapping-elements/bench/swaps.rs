// LeetCode #2948: Make Lexicographically Smallest Array by Swapping
// Elements -- Rust mirror of swaps.kara (★): the numbers sorted with
// their places, cut into runs, each run's places sorted.

fn lexicographically_smallest_array(nums: &[i64], limit: i64) -> Vec<i64> {
    let n = nums.len();
    let mut order: Vec<(i64, usize)> = (0..n).map(|i| (nums[i], i)).collect();
    order.sort();
    let mut answer = vec![0i64; n];
    let mut start = 0;
    while start < n {
        let mut end = start + 1;
        while end < n && order[end].0 - order[end - 1].0 <= limit {
            end += 1;
        }
        let mut places: Vec<usize> = order[start..end].iter().map(|p| p.1).collect();
        places.sort();
        for t in 0..places.len() {
            answer[places[t]] = order[start + t].0;
        }
        start = end;
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 20;
    let rounds = 3;
    let mut seed = 2948;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut nums = Vec::with_capacity(100000);
        for _ in 0..100000 {
            let a = next_random(&mut seed);
            nums.push(1 + (a * 32768 + next_random(&mut seed)) % 1000000000);
        }
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            for x in lexicographically_smallest_array(nums, 20000) {
                check = (check * 31 + x + round) % 1000000007;
            }
        }
    }
    println!("{count} arrays of 100000 numbers, {rounds} rounds: checksum {check}");
}
