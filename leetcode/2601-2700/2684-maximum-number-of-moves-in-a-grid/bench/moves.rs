// LeetCode #2684: Maximum Number of Moves in a Grid -- benchmark. The ★
// arm's walk: the rows the walk can stand on carried a column at a time.
// The same workload as moves.kara, moves.c, go-seq/main.go and moves.py.

fn max_moves(grid: &[Vec<i64>]) -> i64 {
    let m = grid.len() as i64;
    let n = grid[0].len();
    let mut here = vec![true; m as usize];
    let mut moves = 0;
    for c in 0..n - 1 {
        let mut next = vec![false; m as usize];
        let mut any = false;
        for r in 0..m {
            if here[r as usize] {
                for nr in [r - 1, r, r + 1] {
                    if nr >= 0 && nr < m && grid[nr as usize][c + 1] > grid[r as usize][c] {
                        next[nr as usize] = true;
                        any = true;
                    }
                }
            }
        }
        if !any {
            break;
        }
        here = next;
        moves += 1;
    }
    moves
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let m = 300usize;
    let n = 300usize;
    let mut seed = 2684i64;
    let mut grid: Vec<Vec<i64>> = Vec::new();
    for _ in 0..m {
        let mut row = Vec::new();
        for c in 0..n {
            row.push(4 * c as i64 + next_random(&mut seed) % 6);
        }
        grid.push(row);
    }
    let mut check = 0i64;
    for pass in 0..600 {
        for _ in 0..300 {
            let r = (next_random(&mut seed) % m as i64) as usize;
            let c = (next_random(&mut seed) % n as i64) as usize;
            grid[r][c] = 4 * c as i64 + next_random(&mut seed) % 6;
        }
        check = (check * 1009 + max_moves(&grid) + pass) % 1000000007;
    }
    println!("600 passes over a 300 by 300 grid: checksum {}", check);
}
