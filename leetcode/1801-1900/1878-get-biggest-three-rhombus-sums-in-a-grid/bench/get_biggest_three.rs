// LeetCode #1878: Get Biggest Three Rhombus Sums in a Grid -- the bench in
// Rust: the same ★ algorithm and workload as get_biggest_three.kara.

fn keep(top: &mut Vec<i64>, sum: i64) {
    if top.contains(&sum) {
        return;
    }
    top.push(sum);
    top.sort_by(|a, b| b.cmp(a));
    if top.len() > 3 {
        top.pop();
    }
}

fn get_biggest_three(grid: &[Vec<i64>]) -> Vec<i64> {
    let m = grid.len();
    let n = grid[0].len();
    let mut top = Vec::new();
    for r in 0..m {
        for c in 0..n {
            keep(&mut top, grid[r][c]);
            let mut k = 1;
            while r + 2 * k < m && c >= k && c + k < n {
                let mut sum = 0;
                for i in 0..k {
                    sum += grid[r + i][c + i];
                    sum += grid[r + k + i][c + k - i];
                    sum += grid[r + 2 * k - i][c - i];
                    sum += grid[r + k - i][c - k + i];
                }
                keep(&mut top, sum);
                k += 1;
            }
        }
    }
    top
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1878;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..100 {
        let grid: Vec<Vec<i64>> = (0..50).map(|_| (0..50).map(|_| 1 + next_random(&mut seed) % 100000).collect()).collect();
        grids.push(grid);
    }
    let mut check: i64 = 0;
    for call in 0..500i64 {
        for x in get_biggest_three(&grids[((check * 7 + call) % 100) as usize]) {
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("500 calls: checksum {check}");
}
