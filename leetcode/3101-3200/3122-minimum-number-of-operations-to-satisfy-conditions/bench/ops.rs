// LeetCode #3122 bench -- the ★ arm: best[v] is the cheapest for the
// columns so far with the last one made all v; the next column adds its
// cells that are not v to the cheapest best[u], u != v.

fn minimum_operations(grid: &[Vec<i64>]) -> i64 {
    let rows = grid.len();
    let cols = grid[0].len();
    let mut best = [0i64; 10];
    for j in 0..cols {
        let mut have = [0i64; 10];
        for i in 0..rows {
            have[grid[i][j] as usize] += 1;
        }
        let mut next = [0i64; 10];
        for v in 0..10 {
            let mut cheapest = i64::MAX;
            for u in 0..10 {
                if u != v {
                    cheapest = cheapest.min(best[u]);
                }
            }
            next[v] = cheapest + rows as i64 - have[v];
        }
        best = next;
    }
    *best.iter().min().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rows, cols) = (8i64, 600i64, 600i64);
    let mut seed = 3122i64;
    let grids: Vec<Vec<Vec<i64>>> = (0..count)
        .map(|g| {
            let lean = g % 8;
            let favourite: Vec<i64> = (0..cols).map(|_| next_random(&mut seed) % 10).collect();
            (0..rows)
                .map(|_| {
                    (0..cols as usize)
                        .map(|j| if next_random(&mut seed) % 10 < lean { favourite[j] } else { next_random(&mut seed) % 10 })
                        .collect()
                })
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..15 {
        for grid in &grids {
            check = (check * 31 + minimum_operations(grid)) % 1000000007;
        }
    }
    println!("{count} grids of {rows} x {cols}, 15 rounds: checksum {check}");
}
