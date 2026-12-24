// LeetCode #1908 bench -- Rust: the star arm (xor fold over the
// piles) on 200 rounds of 100000 piles of 1 to 100000 stones from
// the LCG.
fn game_of_nim(piles: &[i64]) -> bool {
    piles.iter().fold(0i64, |acc, p| acc ^ p) != 0
}

fn main() {
    let mut seed: i64 = 1908;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let piles: Vec<i64> = (0..100000)
            .map(|_| {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                1 + (seed / 65536) % 100000
            })
            .collect();
        let got = if game_of_nim(&piles) { 1 } else { 0 };
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 rounds of 100000 piles: checksum {}", check);
}
