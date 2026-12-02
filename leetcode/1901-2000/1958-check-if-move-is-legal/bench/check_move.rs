// LeetCode #1958 bench: 100 random boards built once, each cell free one
// time in 3, then 3 * 10^6 calls of the ★ arm, each on the board, the cell
// and the color the checksum so far picks.

fn check_move(board: &[Vec<char>], r_move: i64, c_move: i64, color: char) -> bool {
    // from the move, each of the eight directions walked over the other
    // color's pieces
    let other = if color == 'B' { 'W' } else { 'B' };
    for dr in -1..2 {
        for dc in -1..2 {
            if dr == 0 && dc == 0 {
                continue;
            }
            let mut r = r_move + dr;
            let mut c = c_move + dc;
            let mut passed = 0;
            while r >= 0 && r < 8 && c >= 0 && c < 8 && board[r as usize][c as usize] == other {
                r += dr;
                c += dc;
                passed += 1;
            }
            if passed > 0 && r >= 0 && r < 8 && c >= 0 && c < 8 && board[r as usize][c as usize] == color {
                return true;
            }
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1958;
    let mut boards: Vec<Vec<Vec<char>>> = Vec::new();
    for _ in 0..100 {
        let mut board: Vec<Vec<char>> = Vec::new();
        for _ in 0..8 {
            let mut row: Vec<char> = Vec::new();
            for _ in 0..8 {
                let x = next_random(&mut seed) % 3;
                row.push(if x == 0 { '.' } else if x == 1 { 'B' } else { 'W' });
            }
            board.push(row);
        }
        boards.push(board);
    }
    let mut check: i64 = 0;
    for _ in 0..3000000 {
        let cell = check % 64;
        let color = if check % 2 == 0 { 'B' } else { 'W' };
        let ok = check_move(&boards[(check % 100) as usize], cell / 8, cell % 8, color);
        check = (check * 31 + if ok { 7 } else { 3 }) % 1000000007;
    }
    println!("3000000 calls: checksum {}", check);
}
