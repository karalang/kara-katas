// LeetCode #3276 -- the bench, in Rust, the same as score.kara: over the
// values, with the rows used as a mask, best[m] the largest score using
// exactly the rows in m.

fn max_score(grid: &[Vec<i64>]) -> i64 {
    let rows = grid.len();
    let most = grid.iter().map(|row| *row.iter().max().unwrap()).max().unwrap() as usize;
    let mut holders = vec![0i64; most + 1];
    for (r, row) in grid.iter().enumerate() {
        for &v in row {
            holders[v as usize] |= 1 << r;
        }
    }
    let full = 1usize << rows;
    let mut best = vec![-1i64; full];
    best[0] = 0;
    for v in 1..most + 1 {
        if holders[v] == 0 {
            continue;
        }
        let before = best.clone();
        for mask in 0..full {
            if before[mask] < 0 {
                continue;
            }
            for r in 0..rows {
                if holders[v] >> r & 1 == 1 && mask >> r & 1 == 0 {
                    let next = mask | 1 << r;
                    best[next] = best[next].max(before[mask] + v as i64);
                }
            }
        }
    }
    *best.iter().max().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 grids of 10 by 10, the constraints' most, values from 1 to
    // 100, all drawn before any is answered
    let mut seed = 3276;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..100 {
        grids.push((0..10).map(|_| (0..10).map(|_| 1 + next_random(&mut seed) % 100).collect()).collect());
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for grid in &grids {
        let score = max_score(grid);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    println!("100 grids of 10 by 10: score sum {}, checksum {}", total, check);
}
