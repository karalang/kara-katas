// LeetCode #2542 bench, Rust: the ★ arm (the indices by nums2 from the
// largest down, a min-heap of the k largest nums1 as a `BinaryHeap` of
// `Reverse`) over 20 cases of 100000 pairs, 10 passes.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn max_score(nums1: &[i64], nums2: &[i64], k: usize) -> i64 {
    let mut order: Vec<usize> = (0..nums1.len()).collect();
    order.sort_by_key(|&i| -nums2[i]);
    let mut heap = BinaryHeap::new();
    let mut sum = 0;
    let mut best = 0;
    for &i in &order {
        heap.push(Reverse(nums1[i]));
        sum += nums1[i];
        if heap.len() > k {
            sum -= heap.pop().unwrap().0;
        }
        if heap.len() == k {
            best = best.max(sum * nums2[i]);
        }
    }
    best
}

fn main() {
    let mut seed: i64 = 2542;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut cases: Vec<(Vec<i64>, Vec<i64>, usize)> = Vec::new();
    for _ in 0..20 {
        let a = next_random();
        let k = ((a * 32768 + next_random()) % 100000 + 1) as usize;
        let mut nums1 = Vec::new();
        let mut nums2 = Vec::new();
        for _ in 0..100000 {
            let x = next_random();
            nums1.push((x * 32768 + next_random()) % 100001);
            let y = next_random();
            nums2.push((y * 32768 + next_random()) % 100001);
        }
        cases.push((nums1, nums2, k));
    }
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = (check % 20) as usize;
        for i in 0..20 {
            let (nums1, nums2, k) = &cases[(start + i) % 20];
            check = (check * 131 + max_score(nums1, nums2, *k) + pass) % 1000000007;
        }
    }
    println!("10 passes over 20 cases of 100000 pairs: checksum {}", check);
}
