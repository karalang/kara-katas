// LeetCode #3478 bench -- Rust: the star arm (sort
// by nums1, sweep with a min-heap of the k largest
// swept nums2 and a running sum, equal nums1
// answered as a group before pushing) on 20 random
// cases of n = 100000, k = 1000, nums1 and nums2
// values in 1..1000000 from the LCG (per element
// nums1 drawn, then nums2). The checksum folds
// in every answer element in order, each as check =
// (check * 131 + ans + 1) % 1000000007.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn find_max_sum(nums1: &[i64], nums2: &[i64], k: i64) -> Vec<i64> {
    let n = nums1.len();
    let mut pairs: Vec<(i64, i64, usize)> = (0..n).map(|i| (nums1[i], nums2[i], i)).collect();
    pairs.sort_unstable();
    let mut ans = vec![0i64; n];
    let mut heap: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    let mut heap_sum: i64 = 0;
    let mut i = 0;
    while i < n {
        let mut j = i;
        while j < n && pairs[j].0 == pairs[i].0 {
            ans[pairs[j].2] = heap_sum;
            j += 1;
        }
        for t in i..j {
            heap.push(Reverse(pairs[t].1));
            heap_sum += pairs[t].1;
            if heap.len() as i64 > k {
                heap_sum -= heap.pop().unwrap().0;
            }
        }
        i = j;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3478;
    let mut check: i64 = 0;
    for _c in 0..20 {
        let mut nums1: Vec<i64> = Vec::new();
        let mut nums2: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums1.push(1 + next_random(&mut seed) % 1000000);
            nums2.push(1 + next_random(&mut seed) % 1000000);
        }
        for got in find_max_sum(&nums1, &nums2, 1000) {
            check = (check * 131 + got + 1) % 1000000007;
        }
    }
    println!("20 random cases: checksum {}", check);
}
