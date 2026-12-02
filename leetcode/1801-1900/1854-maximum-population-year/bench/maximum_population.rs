// LeetCode #1854: Maximum Population Year -- the bench in Rust: the ★ arm
// over 3 * 10^5 calls on 1000 lists of 100 people, built once, each born
// from 1950 to 2049 and dying one to 100 years after, up to 2050, each
// call's list drawn from the checksum so far. Each call is handed a slice
// of the list, not a copy.

fn maximum_population(logs: &[Vec<i64>]) -> i64 {
    let mut change = [0i64; 101];
    for log in logs {
        change[(log[0] - 1950) as usize] += 1;
        change[(log[1] - 1950) as usize] -= 1;
    }
    let mut alive = 0;
    let mut most = 0;
    let mut year = 1950;
    for i in 0..101 {
        alive += change[i];
        if alive > most {
            most = alive;
            year = 1950 + i as i64;
        }
    }
    year
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1854;
    let mut lists: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..1000 {
        let mut logs = Vec::new();
        for _ in 0..100 {
            let born = 1950 + next_random(&mut seed) % 100;
            let died = (born + 1 + next_random(&mut seed) % 100).min(2050);
            logs.push(vec![born, died]);
        }
        lists.push(logs);
    }
    let mut check: i64 = 0;
    for call in 0..300000i64 {
        check = (check * 31 + maximum_population(&lists[((check * 7 + call) % 1000) as usize])) % 1000000007;
    }
    println!("300000 calls: checksum {}", check);
}
