// LeetCode #3286 -- the bench, in Rust, the same as walk.kara: 0-1
// breadth-first search for the least health lost reaching each cell,
// safe cells pushed to the front of the deque and unsafe ones to the
// back.
use std::collections::VecDeque;

fn find_safe_walk(grid: &Vec<Vec<i64>>, health: i64) -> bool {
    let rows = grid.len() as i64;
    let cols = grid[0].len() as i64;
    let mut cost: Vec<Vec<i64>> = vec![vec![i64::MAX; cols as usize]; rows as usize];
    let mut deque: VecDeque<(i64, i64)> = VecDeque::new();
    cost[0][0] = grid[0][0];
    deque.push_back((0, 0));
    while let Some((r, c)) = deque.pop_front() {
        for &(dr, dc) in [(0, 1), (1, 0), (0, -1), (-1, 0)].iter() {
            let (nr, nc) = (r + dr, c + dc);
            if nr < 0 || nr >= rows || nc < 0 || nc >= cols {
                continue;
            }
            let through = cost[r as usize][c as usize] + grid[nr as usize][nc as usize];
            if through < cost[nr as usize][nc as usize] {
                cost[nr as usize][nc as usize] = through;
                if grid[nr as usize][nc as usize] == 0 {
                    deque.push_front((nr, nc));
                } else {
                    deque.push_back((nr, nc));
                }
            }
        }
    }
    cost[(rows - 1) as usize][(cols - 1) as usize] < health
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 600 grids of 50 by 50, the constraints' most, with 30 to 59 in 100
    // cells unsafe, all drawn before any is answered; each asked with
    // health 10, 15, 20 and 25
    let mut seed = 3286;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for g in 0..600 {
        let percent = 30 + g % 30;
        grids.push(
            (0..50)
                .map(|_| (0..50).map(|_| if next_random(&mut seed) % 100 < percent { 1 } else { 0 }).collect())
                .collect(),
        );
    }
    let mut safe = 0;
    let mut check = 0i64;
    for grid in &grids {
        for &health in [10, 15, 20, 25].iter() {
            let ok = find_safe_walk(grid, health);
            if ok {
                safe += 1;
            }
            check = (check * 3 + if ok { 2 } else { 1 }) % 1000000007;
        }
    }
    println!("600 grids of 50 by 50, 4 healths: {} safe, checksum {}", safe, check);
}
