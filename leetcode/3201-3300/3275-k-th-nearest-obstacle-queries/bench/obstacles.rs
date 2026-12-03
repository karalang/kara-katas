// LeetCode #3275 -- the bench, in Rust, the same as obstacles.kara: a
// max-heap holding the k nearest distances so far; once there are k,
// the largest held is the k-th nearest.
use std::collections::BinaryHeap;

fn results_array(queries: &[Vec<i64>], k: usize) -> Vec<i64> {
    let mut nearest: BinaryHeap<i64> = BinaryHeap::new();
    let mut results: Vec<i64> = Vec::new();
    for q in queries {
        nearest.push(q[0].abs() + q[1].abs());
        if nearest.len() > k {
            nearest.pop();
        }
        results.push(if nearest.len() == k { *nearest.peek().unwrap() } else { -1 });
    }
    results
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 200000 obstacles, the constraints' most, coordinates from -10^9 to
    // 10^9, queried with k = 1, 10, 100, 1000, 10^4 and 10^5, 6 rounds,
    // all drawn before any is answered
    let mut seed = 3275;
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..200000 {
        let x = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 2000000001 - 1000000000;
        let y = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 2000000001 - 1000000000;
        queries.push(vec![x, y]);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..6 {
        for &k in &[1usize, 10, 100, 1000, 10000, 100000] {
            for r in results_array(&queries, k) {
                total += r;
                check = (check * 31 + r + 1) % 1000000007;
            }
        }
    }
    println!("200000 obstacles, 6 values of k, 6 rounds: result sum {}, checksum {}", total, check);
}
