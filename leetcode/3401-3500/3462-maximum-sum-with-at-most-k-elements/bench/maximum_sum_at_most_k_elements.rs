// LeetCode #3462 bench -- Rust: the star arm (sort each
// row descending, stream its limits[i] prefix through a
// min-heap capped at k) on 100 random 200 x 200 grids
// from the LCG, values in 0..100000, every row's limit
// 100 and k = 5000. The checksum folds in each answer.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn max_sum(grid: &[Vec<i64>], limits: &[i64], k: i64) -> i64 {
    let mut heap: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    for (row, &limit) in grid.iter().zip(limits.iter()) {
        let mut sorted = row.clone();
        sorted.sort_by(|a, b| b.cmp(a));
        for j in 0..limit as usize {
            heap.push(Reverse(sorted[j]));
            if heap.len() as i64 > k {
                heap.pop();
            }
        }
    }
    heap.iter().map(|r| r.0).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3462;
    let mut check: i64 = 0;
    let limits = vec![100i64; 200];
    for _case in 0..100 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _i in 0..200 {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..200 {
                row.push(next_random(&mut seed) % 100000);
            }
            grid.push(row);
        }
        check = (check * 131 + max_sum(&grid, &limits, 5000)) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
