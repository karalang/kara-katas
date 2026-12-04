// LeetCode #3342 -- the bench in Rust, the ★ arm, Dijkstra over the rooms:
// a `BinaryHeap` of (time, row, column), smallest time first. Stepping into a
// neighbour waits until that room opens, then takes 1 second out of a
// room whose row and column add up to an even number and 2 out of an
// odd one. The first time the last room comes off the heap is the
// answer.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_time_to_reach(move_time: &Vec<Vec<i64>>) -> i64 {
    let n = move_time.len() as i64;
    let m = move_time[0].len() as i64;
    let mut best: Vec<Vec<i64>> = vec![vec![i64::MAX; m as usize]; n as usize];
    best[0][0] = 0;
    let mut queue: BinaryHeap<Reverse<(i64, i64, i64)>> = BinaryHeap::new();
    queue.push(Reverse((0, 0, 0)));
    let steps = [(1, 0), (-1, 0), (0, 1), (0, -1)];
    while let Some(Reverse((time, r, c))) = queue.pop() {
        if r == n - 1 && c == m - 1 {
            return time;
        }
        if time > best[r as usize][c as usize] {
            continue;
        }
        let cost = if (r + c) % 2 == 0 { 1 } else { 2 };
        for &(dr, dc) in steps.iter() {
            let (nr, nc) = (r + dr, c + dc);
            if nr >= 0 && nr < n && nc >= 0 && nc < m {
                let arrive = time.max(move_time[nr as usize][nc as usize]) + cost;
                if arrive < best[nr as usize][nc as usize] {
                    best[nr as usize][nc as usize] = arrive;
                    queue.push(Reverse((arrive, nr, nc)));
                }
            }
        }
    }
    best[(n - 1) as usize][(m - 1) as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_grid(seed: &mut i64, n: i64, m: i64, top: i64) -> Vec<Vec<i64>> {
    (0..n).map(|_| (0..m).map(|_| next_random(seed) % (top + 1)).collect()).collect()
}

fn main() {
    // 20 grids of 300 by 300 rooms, all drawn before any is answered,
    // with times from 0 to a top of 0 to 9999
    let mut seed: i64 = 3342;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..20 {
        let top = next_random(&mut seed) % 10000;
        grids.push(random_grid(&mut seed, 300, 300, top));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for grid in &grids {
        let time = min_time_to_reach(grid);
        total += time;
        check = (check * 31 + time) % 1000000007;
    }
    println!("{} grids of 300 by 300: sum {}, checksum {}", grids.len(), total, check);
}
