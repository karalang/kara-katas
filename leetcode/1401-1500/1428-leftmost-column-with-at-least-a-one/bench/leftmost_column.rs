// LeetCode #1428 bench -- Rust: the star arm (staircase) on 20 rounds
// of a 500x500 sorted binary matrix, LCG-drawn row thresholds.

fn leftmost_column(matrix: &[Vec<i32>]) -> i32 {
    if matrix.is_empty() {
        return -1;
    }
    let mut row = 0usize;
    let mut col = matrix[0].len() as i64 - 1;
    let mut answer: i64 = -1;
    while row < matrix.len() && col >= 0 {
        if matrix[row][col as usize] == 1 {
            answer = col;
            col -= 1;
        } else {
            row += 1;
        }
    }
    answer as i32
}

fn main() {
    let mut seed: i64 = 1428;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut matrix: Vec<Vec<i32>> = Vec::with_capacity(500);
        for _ in 0..500 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let first_one = (seed / 65536) % 501;
            let mut row = Vec::with_capacity(500);
            for j in 0..500 {
                row.push(if j >= first_one { 1 } else { 0 });
            }
            matrix.push(row);
        }
        check = (check * 131 + leftmost_column(&matrix) as i64 + 1) % 1000000007;
    }
    println!("20 rounds of 500x500 matrix: checksum {}", check);
}
