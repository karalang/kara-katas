// LeetCode #3078 bench -- the ★ arm: every top-left corner in row-major
// order, each window checked cell by cell with two tables, letter to
// digit and digit to letter.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_pattern(board: &[Vec<i64>], pattern: &[String]) -> [i64; 2] {
    let grid: Vec<Vec<char>> = pattern.iter().map(|row| row.chars().collect()).collect();
    let (h, w) = (grid.len(), grid[0].len());
    for r in 0..=board.len() - h {
        for c in 0..=board[0].len() - w {
            let mut digit_of = [-1i64; 26];
            let mut letter_of = [-1i64; 10];
            let mut fits = true;
            for i in 0..h {
                for j in 0..w {
                    let d = board[r + i][c + j];
                    let p = grid[i][j];
                    if let Some(want) = p.to_digit(10) {
                        fits = fits && want as i64 == d;
                    } else {
                        let l = p as i64 - 'a' as i64;
                        if digit_of[l as usize] == -1 && letter_of[d as usize] == -1 {
                            digit_of[l as usize] = d;
                            letter_of[d as usize] = l;
                        }
                        fits = fits && digit_of[l as usize] == d && letter_of[d as usize] == l;
                    }
                }
            }
            if fits {
                return [r as i64, c as i64];
            }
        }
    }
    [-1, -1]
}

fn main() {
    let (count, size, rounds) = (100, 50usize, 10);
    let letters: Vec<char> = "abcdefghij".chars().collect();
    let mut seed = 3078;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<String>)> = Vec::new();
    for _ in 0..count {
        let board: Vec<Vec<i64>> = (0..size).map(|_| (0..size).map(|_| next_random(&mut seed) % 10).collect()).collect();
        let pattern: Vec<String> = (0..4)
            .map(|i| (0..4).map(|j| letters[board[size - 4 + i][size - 4 + j] as usize]).collect())
            .collect();
        cases.push((board, pattern));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (board, pattern) in cases.iter() {
            let at = find_pattern(board, pattern);
            check = (check * 31 + at[0] * 64 + at[1] + round) % 1000000007;
        }
    }
    println!("{} boards of {} x {}, {} rounds: checksum {}", count, size, size, rounds, check);
}
