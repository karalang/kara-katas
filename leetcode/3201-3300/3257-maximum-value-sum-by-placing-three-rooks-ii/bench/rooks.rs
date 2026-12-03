// LeetCode #3257 -- O(m n), kata 3256's middle arm: name the rooks by
// row, top to bottom. For every row that could hold the middle rook,
// the rook above needs only the best value each column reaches in the
// rows above, and only the three best of those columns; the same
// below. Prefix and suffix tops are kept as running per-column maxima,
// and each middle row tries its own top three against them: 27
// combinations a row.

fn top_three(values: &[i64]) -> Vec<(i64, usize)> {
    // the three largest entries, as (value, column), best first
    let mut top: Vec<(i64, usize)> = Vec::new();
    for (col, &v) in values.iter().enumerate() {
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
    let n = board[0].len();
    // below[r]: the top three column maxima over rows r+1 .. m-1
    let mut below: Vec<Vec<(i64, usize)>> = vec![Vec::new(); m];
    let mut column_best: Vec<i64> = vec![i64::MIN; n];
    for r in (1..m).rev() {
        for c in 0..n {
            column_best[c] = column_best[c].max(board[r][c]);
        }
        below[r - 1] = top_three(&column_best);
    }
    let mut best = i64::MIN;
    let mut column_above: Vec<i64> = board[0].clone();
    for r in 1..m - 1 {
        let above = top_three(&column_above);
        let middle = top_three(&board[r]);
        for &(v1, c1) in &above {
            for &(v2, c2) in &middle {
                if c2 == c1 {
                    continue;
                }
                for &(v3, c3) in &below[r] {
                    if c3 != c1 && c3 != c2 {
                        best = best.max(v1 + v2 + v3);
                    }
                }
            }
        }
        for c in 0..n {
            column_above[c] = column_above[c].max(board[r][c]);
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
    // 16 boards of 500 rows by 500 columns, the constraints' most, with
    // values from -10^9 to 10^9, all drawn before any is answered
    let mut seed = 3257;
    let boards: Vec<Vec<Vec<i64>>> =
        (0..16).map(|_| random_board(500, 500, -1000000000, 1000000000, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for board in &boards {
        let best = maximum_value_sum(board);
        total += best;
        check = (check * 31 + best + 3000000000) % 1000000007;
    }
    println!("16 boards of 500 by 500: best sum {}, checksum {}", total, check);
}
