// LeetCode #2577: Minimum Time to Visit a Cell In a Grid -- the ★ arm's
// Dijkstra, benched; mirrors visit.kara. A min-heap by `Reverse`.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn minimum_time(grid: &[Vec<i64>]) -> i64 {
    if grid[0][1] > 1 && grid[1][0] > 1 {
        return -1;
    }
    let m = grid.len() as i64;
    let n = grid[0].len() as i64;
    let mut best = vec![vec![i64::MAX; n as usize]; m as usize];
    let mut heap = BinaryHeap::new();
    best[0][0] = 0;
    heap.push(Reverse((0i64, 0i64, 0i64)));
    while let Some(Reverse((t, r, c))) = heap.pop() {
        if r == m - 1 && c == n - 1 {
            return t;
        }
        if t > best[r as usize][c as usize] {
            continue;
        }
        for (dr, dc) in [(0, 1), (1, 0), (0, -1), (-1, 0)] {
            let nr = r + dr;
            let nc = c + dc;
            if nr < 0 || nr >= m || nc < 0 || nc >= n {
                continue;
            }
            let open = grid[nr as usize][nc as usize];
            let mut arrive = t + 1;
            if arrive < open {
                arrive = open + (open - arrive) % 2;
            }
            if arrive < best[nr as usize][nc as usize] {
                best[nr as usize][nc as usize] = arrive;
                heap.push(Reverse((arrive, nr, nc)));
            }
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2577;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        let mut grid: Vec<Vec<i64>> = (0..200).map(|_| (0..200).map(|_| next_random(&mut seed) % 2001).collect()).collect();
        grid[0][0] = 0;
        grid[0][1] = 1;
        grids.push(grid);
    }
    let count = grids.len();
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for g in 0..count {
            let r = next_random(&mut seed) % 200;
            let c = next_random(&mut seed) % 200;
            if r + c > 1 {
                grids[g][r as usize][c as usize] = next_random(&mut seed) % 2001;
            }
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + minimum_time(&grids[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("10 passes over 10 grids of 200 by 200: checksum {}", check);
}
