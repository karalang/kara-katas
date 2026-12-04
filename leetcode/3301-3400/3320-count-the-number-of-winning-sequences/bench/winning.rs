// LeetCode #3320 -- the bench in Rust, the ★ arm: a table by Bob's last
// creature and his lead over Alice, offset by n; each round every state
// passes to the two creatures Bob may play next; at the end the states
// with a lead above 0 are summed, modulo 10^9 + 7. 5 games of 1000
// rounds.

fn creature(c: u8) -> i64 {
    match c {
        b'F' => 0,
        b'W' => 1,
        _ => 2,
    }
}

fn point(bob: i64, alice: i64) -> i64 {
    if bob == alice {
        0
    } else if bob == (alice + 1) % 3 {
        1
    } else {
        -1
    }
}

fn count_winning_sequences(s: &str) -> i64 {
    let modulus = 1000000007i64;
    let alice: Vec<i64> = s.bytes().map(creature).collect();
    let n = alice.len() as i64;
    let width = 2 * n + 1;
    let mut ways: Vec<Vec<i64>> = vec![vec![0; width as usize]; 3];
    for b in 0..3 {
        ways[b as usize][(n + point(b, alice[0])) as usize] = 1;
    }
    for i in 1..n as usize {
        let mut next: Vec<Vec<i64>> = vec![vec![0; width as usize]; 3];
        for last in 0..3i64 {
            for lead in 0..width {
                let w = ways[last as usize][lead as usize];
                if w == 0 {
                    continue;
                }
                for b in 0..3i64 {
                    if b != last {
                        let to = (lead + point(b, alice[i])) as usize;
                        next[b as usize][to] = (next[b as usize][to] + w) % modulus;
                    }
                }
            }
        }
        ways = next;
    }
    let mut total = 0;
    for b in 0..3 {
        for lead in n + 1..width {
            total = (total + ways[b][lead as usize]) % modulus;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_rounds(seed: &mut i64, n: i64) -> String {
    let letters = ["F", "W", "E"];
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        parts.push(letters[(next_random(seed) % 3) as usize].to_string());
    }
    parts.join("")
}

fn main() {
    // 5 games of 1000 rounds, the constraints' most, drawn at random, all
    // before any is answered
    let mut seed: i64 = 3320;
    let games: Vec<String> = (0..5).map(|_| random_rounds(&mut seed, 1000)).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for s in &games {
        let ways = count_winning_sequences(s);
        total += ways;
        check = (check * 31 + ways) % 1000000007;
    }
    println!("{} games of 1000 rounds: sum {}, checksum {}", games.len(), total, check);
}
