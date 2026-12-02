// LeetCode #3127 bench -- the ★ arm: each of the four 2 x 2 squares has
// its black cells counted; one change makes it one colour unless it is
// two and two.

fn can_make_square(grid: &[Vec<char>]) -> bool {
    for i in 0..2 {
        for j in 0..2 {
            let mut black = 0;
            for (di, dj) in [(0, 0), (0, 1), (1, 0), (1, 1)] {
                if grid[i + di][j + dj] == 'B' {
                    black += 1;
                }
            }
            if black != 2 {
                return true;
            }
        }
    }
    false
}

fn main() {
    let rounds = 10000i64;
    let grids: Vec<Vec<Vec<char>>> = (0..512)
        .map(|bits: i64| (0..3).map(|i| (0..3).map(|j| if (bits >> (3 * i + j)) & 1 == 1 { 'B' } else { 'W' }).collect()).collect())
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for (bits, g) in grids.iter().enumerate() {
            if can_make_square(g) {
                check = (check * 31 + (bits as i64 + round) % 512 + 1) % 1000000007;
            }
        }
    }
    println!("512 grids, {rounds} rounds: checksum {check}");
}
