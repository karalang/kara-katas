// LeetCode #3003: Maximize the Number of Partitions After Operations --
// the bench twin of parts.kara: the greedy cut scanned from each end,
// and each place's two open pieces joined through it.

fn scan(letters: &[i64], k: i64) -> Vec<(i64, i64, i64)> {
    let mut states = Vec::new();
    let (mut closed, mut mask, mut size) = (0i64, 0i64, 0i64);
    for &x in letters {
        states.push((closed, mask, size));
        let bit = 1i64 << x;
        if mask & bit == 0 {
            if size == k {
                closed += 1;
                mask = 0;
                size = 0;
            }
            mask |= bit;
            size += 1;
        }
    }
    states
}

fn max_partitions_after_operations(s: &str, k: i64) -> i64 {
    let letters: Vec<i64> = s.bytes().map(|c| (c - b'a') as i64).collect();
    let n = letters.len();
    let reversed: Vec<i64> = letters.iter().rev().cloned().collect();
    let left = scan(&letters, k);
    let right = scan(&reversed, k);
    let mut best = 0;
    for i in 0..n {
        let (left_closed, left_mask, left_size) = left[i];
        let (right_closed, right_mask, right_size) = right[n - 1 - i];
        let joined = (left_mask | right_mask).count_ones() as i64;
        let mut pieces = left_closed + right_closed + 2;
        if left_size == k && right_size == k && joined < 26 {
            pieces += 1;
        } else if (joined + 1).min(26) <= k {
            pieces -= 1;
        }
        best = best.max(pieces);
    }
    best
}

static mut SEED: i64 = 3003;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (200, 20i64);
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..count {
        let alphabet = [3, 6, 26][(next_random() % 3) as usize];
        let s: String = (0..10000).map(|_| (b'a' + (next_random() % alphabet) as u8) as char).collect();
        let k = 1 + next_random() % 26;
        cases.push((s, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (s, k) in &cases {
            check = (check * 31 + max_partitions_after_operations(s, *k) + round) % 1000000007;
        }
    }
    println!("{} strings of 10000 letters, {} rounds: checksum {}", count, rounds, check);
}
