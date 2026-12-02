// LeetCode #1962 bench: ten lists of 10^5 random piles of 1 to 10^4
// stones built once, then 50 calls of the ★ arm, each on the list the
// checksum so far picks with 10^5 operations.

use std::collections::BinaryHeap;

fn min_stone_sum(piles: &[i64], k: i64) -> i64 {
    // the largest pile halved each time, the piles kept in a `BinaryHeap`,
    // which pops the largest first
    let mut heap = BinaryHeap::from(piles.to_vec());
    for _ in 0..k {
        let top = heap.pop().unwrap();
        heap.push(top - top / 2);
    }
    heap.iter().sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1962;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let piles: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 10000).collect();
        lists.push(piles);
    }
    let mut check: i64 = 0;
    for _ in 0..50 {
        check = (check * 31 + min_stone_sum(&lists[(check % 10) as usize], 100000)) % 1000000007;
    }
    println!("50 calls: checksum {}", check);
}
