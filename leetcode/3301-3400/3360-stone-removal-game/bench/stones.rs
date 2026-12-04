// LeetCode #3360 -- the bench in Rust, the ★ arm: the game played out,
// 10 stones first and one fewer each turn, Alice winning when Bob is the
// one left unable to move.

fn can_alice_win(n: i64) -> bool {
    let mut left = n;
    let mut take = 10;
    let mut alice = true;
    while left >= take {
        left -= take;
        take -= 1;
        alice = !alice;
    }
    !alice
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100000 random n from 1 to 50, the constraints' range, drawn once;
    // then 150 passes over all of them
    let mut seed: i64 = 3360;
    let ns: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 50).collect();
    let mut trues: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..150 {
        for &n in &ns {
            let got = if can_alice_win(n) { 1 } else { 0 };
            trues += got;
            check = (check * 31 + got + n) % 1000000007;
        }
    }
    println!("150 passes over 100000 n: {} true, checksum {}", trues, check);
}
