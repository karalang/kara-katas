// LeetCode #2658: Maximum Number of Fish in a Grid -- the ★ arm in Rust,
// benched: each lake swept by a depth-first search with an explicit
// stack, the largest catch kept, and the same workload as fish.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn cell(seed: &mut i64) -> i64 {
    if next_random(seed) % 10 < 6 {
        next_random(seed) % 10 + 1
    } else {
        0
    }
}

fn find_max_fish(grid: &[Vec<i64>]) -> i64 {
    let m = grid.len() as i64;
    let n = grid[0].len() as i64;
    let mut seen = vec![vec![false; n as usize]; m as usize];
    let mut best = 0;
    for r in 0..m as usize {
        for c in 0..n as usize {
            if grid[r][c] == 0 || seen[r][c] {
                continue;
            }
            seen[r][c] = true;
            let mut stack = vec![(r as i64, c as i64)];
            let mut total = 0;
            while let Some((i, j)) = stack.pop() {
                total += grid[i as usize][j as usize];
                for (di, dj) in [(-1, 0), (1, 0), (0, -1), (0, 1)] {
                    let a = i + di;
                    let b = j + dj;
                    if a >= 0 && a < m && b >= 0 && b < n {
                        let (au, bu) = (a as usize, b as usize);
                        if grid[au][bu] > 0 && !seen[au][bu] {
                            seen[au][bu] = true;
                            stack.push((a, b));
                        }
                    }
                }
            }
            if total > best {
                best = total;
            }
        }
    }
    best
}

fn main() {
    let size = 1000i64;
    let mut seed = 2658i64;
    let mut grid: Vec<Vec<i64>> = Vec::new();
    for _ in 0..size {
        let row: Vec<i64> = (0..size).map(|_| cell(&mut seed)).collect();
        grid.push(row);
    }
    let mut check: i64 = 0;
    for pass in 0..20i64 {
        for _ in 0..1000 {
            let i = (next_random(&mut seed) % size) as usize;
            let j = (next_random(&mut seed) % size) as usize;
            grid[i][j] = cell(&mut seed);
        }
        let answer = find_max_fish(&grid);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    println!("20 passes over a 1000 by 1000 grid: checksum {}", check);
}
