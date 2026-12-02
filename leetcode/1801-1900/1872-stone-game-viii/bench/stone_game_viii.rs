// LeetCode #1872: Stone Game VIII -- the bench in Rust: the same ★
// algorithm and workload as stone_game_viii.kara.

fn stone_game_viii(stones: &[i64]) -> i64 {
    let n = stones.len();
    let mut prefix = stones.to_vec();
    for i in 1..n {
        prefix[i] += prefix[i - 1];
    }
    let mut best = prefix[n - 1];
    for i in (1..n - 1).rev() {
        best = best.max(prefix[i] - best);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1872;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..200 {
        let stones: Vec<i64> = (0..10000).map(|_| next_random(&mut seed) % 20001 - 10000).collect();
        lists.push(stones);
    }
    let mut check: i64 = 0;
    for call in 0..10000i64 {
        let diff = stone_game_viii(&lists[((check * 7 + call) % 200) as usize]);
        check = ((check * 31 + diff) % 1000000007 + 1000000007) % 1000000007;
    }
    println!("10000 calls: checksum {check}");
}
