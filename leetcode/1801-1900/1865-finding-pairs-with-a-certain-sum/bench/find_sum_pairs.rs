// LeetCode #1865: Finding Pairs With a Certain Sum -- the bench in Rust: the
// same ★ algorithm and workload as find_sum_pairs.kara.
use std::collections::HashMap;

struct FindSumPairs {
    nums1: Vec<i64>,
    nums2: Vec<i64>,
    counts: HashMap<i64, i64>,
}

impl FindSumPairs {
    fn new(nums1: Vec<i64>, nums2: Vec<i64>) -> Self {
        let mut counts = HashMap::new();
        for &x in &nums2 {
            *counts.entry(x).or_insert(0) += 1;
        }
        FindSumPairs { nums1, nums2, counts }
    }

    fn add(&mut self, index: usize, val: i64) {
        let old = self.nums2[index];
        *self.counts.entry(old).or_insert(0) -= 1;
        self.nums2[index] = old + val;
        *self.counts.entry(old + val).or_insert(0) += 1;
    }

    fn count(&self, tot: i64) -> i64 {
        let mut pairs = 0;
        for &x in &self.nums1 {
            pairs += self.counts.get(&(tot - x)).copied().unwrap_or(0);
        }
        pairs
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1865;
    let nums1: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 1000).collect();
    let nums2: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 1000).collect();
    let mut pairs = FindSumPairs::new(nums1, nums2);
    let mut check: i64 = 0;
    for call in 0..400000i64 {
        let r = check * 7 + call;
        if r % 2 == 0 {
            pairs.add((r % 100000) as usize, 1 + r % 1000);
            check = (check * 31 + 1) % 1000000007;
        } else {
            check = (check * 31 + pairs.count(2 + r % 2000)) % 1000000007;
        }
    }
    println!("400000 calls: checksum {}", check);
}
