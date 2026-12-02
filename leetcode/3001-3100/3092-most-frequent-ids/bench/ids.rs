// LeetCode #3092 bench -- the ★ arm's mirror: counts in a `HashMap`,
// every new (count, id) on a `BinaryHeap` (largest first), stale tops
// popped.
use std::collections::{BinaryHeap, HashMap};

fn most_frequent_i_ds(nums: &[i64], freq: &[i64]) -> Vec<i64> {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    let mut heap: BinaryHeap<(i64, i64)> = BinaryHeap::new();
    let mut ans: Vec<i64> = Vec::new();
    for i in 0..nums.len() {
        let id = nums[i];
        let count = counts.get(&id).copied().unwrap_or(0) + freq[i];
        counts.insert(id, count);
        heap.push((count, id));
        while let Some(&(top, top_id)) = heap.peek() {
            if counts[&top_id] == top {
                break;
            }
            heap.pop();
        }
        ans.push(heap.peek().map(|&(top, _)| top).unwrap_or(0));
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn steps(seed: &mut i64, n: i64, ids: i64, most: i64) -> (Vec<i64>, Vec<i64>) {
    let mut held = vec![0i64; (ids + 1) as usize];
    let mut nums = Vec::new();
    let mut freq = Vec::new();
    for _ in 0..n {
        let id = 1 + next_random(seed) % ids;
        let f = if held[id as usize] > 0 && next_random(seed) % 2 == 0 {
            -(1 + next_random(seed) % held[id as usize])
        } else {
            1 + next_random(seed) % most
        };
        held[id as usize] += f;
        nums.push(id);
        freq.push(f);
    }
    (nums, freq)
}

fn main() {
    let (runs, n, ids) = (10, 200000i64, 50000i64);
    let mut seed: i64 = 3092;
    let cases: Vec<(Vec<i64>, Vec<i64>)> = (0..runs).map(|_| steps(&mut seed, n, ids, 100000)).collect();
    let mut check: i64 = 0;
    for (nums, freq) in cases.iter() {
        for a in most_frequent_i_ds(nums, freq) {
            check = (check * 31 + a) % 1000000007;
        }
    }
    println!("{} runs of {} steps over {} ids: checksum {}", runs, n, ids, check);
}
