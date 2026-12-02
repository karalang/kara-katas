// LeetCode #1927: Sum Game -- bench: the ★ arm over 20 strings of 10^5
// characters built once, 1000 calls

fn sum_game(num: &str) -> bool {
    let bytes = num.as_bytes();
    let half = bytes.len() / 2;
    let mut sum = [0i64, 0];
    let mut marks = [0i64, 0];
    for i in 0..bytes.len() {
        let side = if i < half { 0 } else { 1 };
        if bytes[i] == b'?' {
            marks[side] += 1;
        } else {
            sum[side] += (bytes[i] - b'0') as i64;
        }
    }
    (marks[0] + marks[1]) % 2 == 1 || 2 * (sum[0] - sum[1]) != 9 * (marks[1] - marks[0])
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn game_of(seed: &mut i64) -> String {
    (0..100000)
        .map(|_| {
            let x = next_random(seed) % 15;
            if x < 5 { '?' } else { (b'0' + (x - 5) as u8) as char }
        })
        .collect()
}

fn main() {
    let mut seed = 1927;
    let mut games: Vec<String> = Vec::new();
    for _ in 0..20 {
        games.push(game_of(&mut seed));
    }
    let mut check: i64 = 0;
    for i in 0..1000i64 {
        let wins = sum_game(&games[((check + i) % 20) as usize]);
        check = (check * 31 + if wins { 1 } else { 2 }) % 1000000007;
    }
    println!("1000 calls: checksum {}", check);
}
