// Mirror of submatrices.kara (the ★ arm) and its bench.

fn number_of_submatrices(grid: &[Vec<char>]) -> i64 {
    let n = grid[0].len();
    let mut col_x: Vec<i64> = vec![0; n];
    let mut col_y: Vec<i64> = vec![0; n];
    let mut count = 0;
    for row in grid.iter() {
        let mut xs = 0;
        let mut ys = 0;
        for j in 0..n {
            if row[j] == 'X' {
                col_x[j] += 1;
            } else if row[j] == 'Y' {
                col_y[j] += 1;
            }
            xs += col_x[j];
            ys += col_y[j];
            if xs > 0 && xs == ys {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(m: usize, n: usize, odds: i64, seed: &mut i64) -> Vec<Vec<char>> {
    (0..m)
        .map(|_| {
            (0..n)
                .map(|_| {
                    let r = next_random(seed) % odds;
                    if r == 0 { 'X' } else if r == 1 { 'Y' } else { '.' }
                })
                .collect()
        })
        .collect()
}

fn main() {
    let mut seed = 3212;
    let grids: Vec<Vec<Vec<char>>> = [2, 3, 5].iter().map(|&odds| draw(1000, 1000, odds, &mut seed)).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..8 {
        for grid in grids.iter() {
            let count = number_of_submatrices(grid);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    println!("3 grids of 1000 x 1000, 8 rounds: count sum {}, checksum {}", total, check);
}
