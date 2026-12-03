// LeetCode #3240 -- with every row and every column a palindrome, the
// cells fall into groups of four mirrored across both middles, each
// made all 0s or all 1s for the fewer flips. An odd middle row or
// column pairs its cells two by two; a pair that differs costs a flip,
// and the pairs of 1s must hold a multiple of four 1s, which costs 2
// more only when no differing pair can be turned to fix the count. The
// centre cell of an odd by odd grid must be 0. O(m n)

fn min_flips(grid: &[Vec<i64>]) -> i64 {
    let (m, n) = (grid.len(), grid[0].len());
    let mut flips = 0i64;
    for i in 0..m / 2 {
        for j in 0..n / 2 {
            let ones = grid[i][j] + grid[i][n - 1 - j] + grid[m - 1 - i][j] + grid[m - 1 - i][n - 1 - j];
            flips += ones.min(4 - ones);
        }
    }
    // the cells of an odd middle row or column, in mirrored pairs
    let mut differing = 0i64;
    let mut paired_ones = 0i64;
    if m % 2 == 1 {
        let row = m / 2;
        for j in 0..n / 2 {
            if grid[row][j] != grid[row][n - 1 - j] {
                differing += 1;
            } else if grid[row][j] == 1 {
                paired_ones += 2;
            }
        }
    }
    if n % 2 == 1 {
        let column = n / 2;
        for i in 0..m / 2 {
            if grid[i][column] != grid[m - 1 - i][column] {
                differing += 1;
            } else if grid[i][column] == 1 {
                paired_ones += 2;
            }
        }
    }
    flips += if differing > 0 { differing } else { paired_ones % 4 };
    if m % 2 == 1 && n % 2 == 1 {
        flips += grid[m / 2][n / 2];
    }
    flips
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_grid(m: i64, n: i64, one_in: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    // an m by n grid, each cell a 1 one time in one_in
    (0..m).map(|_| (0..n).map(|_| if next_random(seed) % one_in == 0 { 1 } else { 0 }).collect()).collect()
}

fn main() {
    // 30 grids of up to 200000 cells, the constraints' most, 100 to 999
    // rows, a 1 one time in 2 to 5; all drawn before any is answered,
    // each answered 8 rounds over
    let mut seed = 3240i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..30 {
        let m = 100 + next_random(&mut seed) % 900;
        let one_in = 2 + next_random(&mut seed) % 4;
        grids.push(random_grid(m, 200000 / m, one_in, &mut seed));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..8 {
        for grid in &grids {
            let flips = min_flips(grid);
            total += flips;
            check = (check * 31 + flips) % 1000000007;
        }
    }
    println!("30 grids of up to 200000 cells, 8 rounds: flip sum {}, checksum {}", total, check);
}
