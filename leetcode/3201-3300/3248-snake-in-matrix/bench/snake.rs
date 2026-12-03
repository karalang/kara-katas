// LeetCode #3248 -- the snake's row and column, moved one cell for each
// command; the answer is the cell's number, row * n + column. O(k)

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn final_position_of_snake(n: i64, commands: &[String]) -> i64 {
    let (mut row, mut col) = (0i64, 0i64);
    for command in commands {
        match command.as_str() {
            "UP" => row -= 1,
            "DOWN" => row += 1,
            "LEFT" => col -= 1,
            _ => col += 1,
        }
    }
    row * n + col
}

fn random_walk(n: i64, count: usize, seed: &mut i64) -> Vec<String> {
    // count commands from cell 0, each drawn from the four until one
    // keeps the snake in the grid
    let names = ["UP", "RIGHT", "DOWN", "LEFT"];
    let steps = [(-1, 0), (0, 1), (1, 0), (0, -1)];
    let (mut row, mut col) = (0i64, 0i64);
    let mut commands: Vec<String> = Vec::new();
    while commands.len() < count {
        let d = (next_random(seed) % 4) as usize;
        let (r, c) = (row + steps[d].0, col + steps[d].1);
        if 0 <= r && r < n && 0 <= c && c < n {
            row = r;
            col = c;
            commands.push(names[d].to_string());
        }
    }
    commands
}

fn main() {
    // 20000 random walks of 100 commands on a 10 by 10 grid, the
    // constraints' most, all drawn before any is answered; each answered
    // 30 times
    let mut seed = 3248;
    let walks: Vec<Vec<String>> = (0..20000).map(|_| random_walk(10, 100, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..30 {
        for walk in &walks {
            let cell = final_position_of_snake(10, walk);
            total += cell;
            check = (check * 31 + cell) % 1000000007;
        }
    }
    println!("20000 walks of 100 commands, 30 rounds: cell sum {}, checksum {}", total, check);
}
