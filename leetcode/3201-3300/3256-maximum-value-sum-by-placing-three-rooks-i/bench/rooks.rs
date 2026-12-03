// LeetCode #3256 -- three rooks in three different rows and columns.
// In any best placement, each rook can be moved to one of the three
// best cells of its own row: the other two rooks block at most two
// columns, so one of the row's top three is free and no worse. So each
// row keeps its top three cells, found in one pass, and every triple
// of rows tries its 27 combinations. O(m n + m^3)

fn top_three(row: &[i64]) -> Vec<(i64, usize)> {
    // the three largest cells of the row, as (value, column), best first
    let mut top: Vec<(i64, usize)> = Vec::new();
    for (col, &v) in row.iter().enumerate() {
        top.push((v, col));
        let mut i = top.len() - 1;
        while i > 0 && top[i].0 > top[i - 1].0 {
            top.swap(i, i - 1);
            i -= 1;
        }
        if top.len() > 3 {
            top.pop();
        }
    }
    top
}

fn maximum_value_sum(board: &[Vec<i64>]) -> i64 {
    let m = board.len();
    let tops: Vec<Vec<(i64, usize)>> = board.iter().map(|row| top_three(row)).collect();
    let mut best = i64::MIN;
    for r1 in 0..m {
        for r2 in r1 + 1..m {
            for r3 in r2 + 1..m {
                for &(v1, c1) in &tops[r1] {
                    for &(v2, c2) in &tops[r2] {
                        if c2 == c1 {
                            continue;
                        }
                        for &(v3, c3) in &tops[r3] {
                            if c3 != c1 && c3 != c2 {
                                best = best.max(v1 + v2 + v3);
                            }
                        }
                    }
                }
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_board(m: usize, n: usize, low: i64, high: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    // an m by n board of values from low to high; a value is drawn from
    // two random numbers, since one reaches only 32767
    (0..m)
        .map(|_| {
            (0..n)
                .map(|_| {
                    let a = next_random(seed);
                    let b = next_random(seed);
                    low + (a * 32768 + b) % (high - low + 1)
                })
                .collect()
        })
        .collect()
}

fn main() {
    // 10 boards of 100 rows by 100 columns, the constraints' most, with
    // values from -10^9 to 10^9, all drawn before any is answered
    let mut seed = 3256;
    let boards: Vec<Vec<Vec<i64>>> =
        (0..10).map(|_| random_board(100, 100, -1000000000, 1000000000, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for board in &boards {
        let best = maximum_value_sum(board);
        total += best;
        check = (check * 31 + best + 3000000000) % 1000000007;
    }
    println!("10 boards of 100 by 100: best sum {}, checksum {}", total, check);
}
