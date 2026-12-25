// LeetCode #3546 bench -- Rust: the star
// arm (total plus running row/column
// prefixes) on 160 grids of 200x500
// generated in the loop from the LCG
// (seed 3546), entries 1..=9. Every
// fourth grid is planted: only its top
// 100 rows are drawn and the bottom 100
// are those rows mirrored back, so the
// horizontal cut after row 100 partitions
// it. The other grids are drawn whole
// and, if their total is odd, the corner
// entry is bumped by 1 -- without that,
// half of them would answer false on
// parity alone after a single pass; with
// it, every grid runs the full row and
// column prefix walks unless a cut hits
// half. Generation is inside the timed
// region. The checksum folds each answer
// as a bit: check = (check * 131 + bit)
// % 1000000007.

fn can_partition(grid: &Vec<Vec<i64>>) -> bool {
    let m = grid.len();
    let n = grid[0].len();
    let mut total: i64 = 0;
    for i in 0..m {
        for j in 0..n {
            total += grid[i][j];
        }
    }
    if total % 2 == 1 {
        return false;
    }
    let half = total / 2;
    let mut prefix: i64 = 0;
    for i in 0..m - 1 {
        for j in 0..n {
            prefix += grid[i][j];
        }
        if prefix == half {
            return true;
        }
        if prefix > half {
            break;
        }
    }
    prefix = 0;
    for j in 0..n - 1 {
        for i in 0..m {
            prefix += grid[i][j];
        }
        if prefix == half {
            return true;
        }
        if prefix > half {
            break;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3546;
    let mut check: i64 = 0;
    for idx in 0..160 {
        let planted = idx % 4 == 3;
        let drawn = if planted { 100 } else { 200 };
        let mut grid: Vec<Vec<i64>> = Vec::new();
        let mut total: i64 = 0;
        for _i in 0..drawn {
            let mut row: Vec<i64> = Vec::new();
            for _j in 0..500 {
                let v = 1 + next_random(&mut seed) % 9;
                total += v;
                row.push(v);
            }
            grid.push(row);
        }
        if planted {
            for i in 0..100 {
                let mut row: Vec<i64> = Vec::new();
                for j in 0..500 {
                    row.push(grid[99 - i][j]);
                }
                grid.push(row);
            }
        } else if total % 2 == 1 {
            grid[0][0] += 1;
        }
        let bit: i64 = if can_partition(&grid) {
            1
        } else {
            0
        };
        check = (check * 131 + bit) % 1000000007;
    }
    println!("160 cases: checksum {}", check);
}
