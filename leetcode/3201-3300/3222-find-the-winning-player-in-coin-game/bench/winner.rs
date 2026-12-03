// LeetCode #3222 -- count the turns: a turn takes exactly one 75 and
// four 10s, the only way to make 115, so the game lasts min(x, y / 4)
// turns, and Alice, who moves first, wins when that count is odd. O(1)

fn losing_player(x: i64, y: i64) -> String {
    let turns = x.min(y / 4);
    if turns % 2 == 1 { "Alice".to_string() } else { "Bob".to_string() }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3222;
    let mut games: Vec<(i64, i64)> = Vec::new();
    for _ in 0..100000 {
        let x = 1 + next_random(&mut seed) % 100;
        let y = 1 + next_random(&mut seed) % 100;
        games.push((x, y));
    }
    let mut alice = 0;
    let mut check: i64 = 0;
    for _ in 0..250 {
        for &(x, y) in games.iter() {
            let name = losing_player(x, y);
            if name == "Alice" {
                alice += 1;
            }
            check = (check * 31 + name.len() as i64) % 1000000007;
        }
    }
    println!("100000 games, 250 rounds: Alice wins {alice}, checksum {check}");
}
