// LeetCode #1914: Cyclically Rotating a Grid --
// the bench in Rust: the ★ arm over 20000 calls, as rotate_grid.kara.

fn rotate_grid(grid: &[Vec<i64>], k: i64) -> Vec<Vec<i64>> {
    let m = grid.len();
    let n = grid[0].len();
    let mut out = grid.to_vec();
    for layer in 0..m.min(n) / 2 {
        let (top, left, bottom, right) = (layer, layer, m - 1 - layer, n - 1 - layer);
        let mut cells: Vec<(usize, usize)> = Vec::new();
        for j in left..right {
            cells.push((top, j));
        }
        for i in top..bottom {
            cells.push((i, right));
        }
        for j in (left + 1..right + 1).rev() {
            cells.push((bottom, j));
        }
        for i in (top + 1..bottom + 1).rev() {
            cells.push((i, left));
        }
        let len = cells.len();
        let shift = k as usize % len;
        for p in 0..len {
            let (i, j) = cells[p];
            let (si, sj) = cells[(p + shift) % len];
            out[i][j] = grid[si][sj];
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1914;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..20 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _ in 0..50 {
            grid.push((0..50).map(|_| 1 + next_random(&mut seed) % 5000).collect());
        }
        grids.push(grid);
    }
    let mut check: i64 = 0;
    for i in 0..20000i64 {
        let k = 1 + (check * 7919 + i) % 1000000000;
        let turned = rotate_grid(&grids[((check + i) % 20) as usize], k);
        let (a, b) = ((i % 50) as usize, ((i / 50) % 50) as usize);
        check = (check * 31 + turned[a][b] + turned[49 - a][0]) % 1000000007;
    }
    println!("20000 calls: checksum {}", check);
}
