// LeetCode #1861: Rotating the Box -- the bench in Rust: the ★ arm over 200
// calls on 10 boxes of 500 by 500 places, each a stone, an obstacle or
// empty at random, built once, each call's box drawn from the checksum so
// far. Each call is handed a borrow of the box, not a copy.

fn rotate_the_box(grid: &[Vec<char>]) -> Vec<Vec<char>> {
    let m = grid.len();
    let n = grid[0].len();
    let mut out = vec![vec!['.'; m]; n];
    for i in 0..m {
        let mut land = n as i64 - 1;
        for j in (0..n).rev() {
            let c = grid[i][j];
            if c == '*' {
                out[j][m - 1 - i] = '*';
                land = j as i64 - 1;
            } else if c == '#' {
                out[land as usize][m - 1 - i] = '#';
                land -= 1;
            }
        }
    }
    out
}

static mut SEED: i64 = 1861;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let mut boxes: Vec<Vec<Vec<char>>> = Vec::new();
    for b in 0..10 {
        let walls = 2 + b;
        let mut g = Vec::new();
        for _ in 0..500 {
            let mut row = Vec::new();
            for _ in 0..500 {
                let r = next_random() % (walls * 2);
                row.push(if r == 0 { '*' } else if r % 2 == 0 { '#' } else { '.' });
            }
            g.push(row);
        }
        boxes.push(g);
    }
    let mut check: i64 = 0;
    for call in 0..200i64 {
        let out = rotate_the_box(&boxes[((check * 7 + call) % 10) as usize]);
        let at = ((check + call) % 500) as usize;
        for &c in &out[at] {
            check = (check * 31 + c as i64) % 1000000007;
        }
    }
    println!("200 calls: checksum {}", check);
}
