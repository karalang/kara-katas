// LeetCode #2617 bench -- Rust: the star arm
// (breadth-first search over row and column BTreeSets
// of unvisited cells) on 24 random grids of 128 by 128
// from the LCG at seed 2617, values 0..24 drawn row by
// row, each grid's dimensions and answer folded into
// the checksum.

use std::collections::{BTreeSet, VecDeque};

fn minimum_visited_cells(grid: &[Vec<i64>]) -> i64 {
    let m = grid.len();
    let n = grid[0].len();
    let mut rows: Vec<BTreeSet<i64>> = (0..m)
        .map(|_| (0..n as i64).collect())
        .collect();
    let mut cols: Vec<BTreeSet<i64>> = (0..n)
        .map(|_| (0..m as i64).collect())
        .collect();
    let mut dist = vec![vec![-1i64; n]; m];
    rows[0].remove(&0);
    cols[0].remove(&0);
    dist[0][0] = 1;
    let mut queue: VecDeque<(i64, i64)> = VecDeque::new();
    queue.push_back((0, 0));
    while let Some((i, j)) = queue.pop_front() {
        if i as usize == m - 1 && j as usize == n - 1 {
            return dist[i as usize][j as usize];
        }
        let reach = grid[i as usize][j as usize];
        let right: Vec<i64> = if j < (j + reach).min(n as i64 - 1) {
            rows[i as usize]
                .range(j + 1..=(j + reach).min(n as i64 - 1))
                .copied()
                .collect()
        } else {
            Vec::new()
        };
        for c in right {
            rows[i as usize].remove(&c);
            cols[c as usize].remove(&i);
            dist[i as usize][c as usize] = dist[i as usize][j as usize] + 1;
            queue.push_back((i, c));
        }
        let down: Vec<i64> = if i < (i + reach).min(m as i64 - 1) {
            cols[j as usize]
                .range(i + 1..=(i + reach).min(m as i64 - 1))
                .copied()
                .collect()
        } else {
            Vec::new()
        };
        for r in down {
            cols[j as usize].remove(&r);
            rows[r as usize].remove(&j);
            dist[r as usize][j as usize] = dist[i as usize][j as usize] + 1;
            queue.push_back((r, j));
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn main() {
    let mut seed: i64 = 2617;
    let mut check: i64 = 0;
    for _ in 0..24 {
        let grid: Vec<Vec<i64>> = (0..128)
            .map(|_| (0..128).map(|_| next_random(&mut seed) % 25).collect())
            .collect();
        let got = minimum_visited_cells(&grid);
        check = fold(fold(fold(check, 128), 128), got);
    }
    println!("24 random cases: checksum {}", check);
}
