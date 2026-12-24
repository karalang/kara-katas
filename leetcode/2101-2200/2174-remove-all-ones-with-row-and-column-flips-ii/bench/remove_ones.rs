// LeetCode #2174 bench -- Rust: the star arm (breadth-first
// search over bitmask states, a clear mask per cell, distance
// table of 2^(rows * cols) entries) on 100000 random grids from
// the LCG: 1..4 rows and 1..4 columns, trimmed so rows * cols
// <= 15, each cell a one with chance one half.
use std::collections::VecDeque;

fn remove_ones(grid: &Vec<Vec<i64>>) -> i64 {
    let rows = grid.len() as i64;
    let cols = grid[0].len() as i64;
    let cells = rows * cols;
    let mut start: i64 = 0;
    let mut clear: Vec<i64> = Vec::new();
    for r in 0..rows {
        for c in 0..cols {
            if grid[r as usize][c as usize] == 1 {
                start |= 1 << (r * cols + c);
            }
            let mut mask: i64 = 0;
            for cc in 0..cols {
                mask |= 1 << (r * cols + cc);
            }
            for rr in 0..rows {
                mask |= 1 << (rr * cols + c);
            }
            clear.push(mask);
        }
    }
    let mut dist = vec![-1i64; 1usize << cells];
    let mut queue: VecDeque<i64> = VecDeque::new();
    dist[start as usize] = 0;
    queue.push_back(start);
    while let Some(state) = queue.pop_front() {
        if state == 0 {
            return dist[state as usize];
        }
        for cell in 0..cells {
            if state & (1 << cell) != 0 {
                let next = state & !clear[cell as usize];
                if dist[next as usize] < 0 {
                    dist[next as usize] = dist[state as usize] + 1;
                    queue.push_back(next);
                }
            }
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_grid(seed: &mut i64) -> Vec<Vec<i64>> {
    let rows = 1 + next_random(seed) % 4;
    let mut cols = 1 + next_random(seed) % 4;
    if rows * cols > 15 {
        cols = 15 / rows;
    }
    let mut grid: Vec<Vec<i64>> = Vec::new();
    for _ in 0..rows {
        let mut row: Vec<i64> = Vec::new();
        for _ in 0..cols {
            row.push(next_random(seed) % 2);
        }
        grid.push(row);
    }
    grid
}

fn main() {
    let mut seed: i64 = 2174;
    let mut check: i64 = 0;
    for _ in 0..100000 {
        let got = remove_ones(&random_grid(&mut seed));
        check = (check * 131 + got) % 1000000007;
    }
    println!("100000 random grids: checksum {}", check);
}
