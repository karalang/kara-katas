// LeetCode #3259 -- two running bests: the most energy over the hours so
// far ending with drink A this hour, and with drink B. Drinking A this
// hour follows A last hour, or B two hours ago with last hour lost to
// the switch. Four numbers carry the last two hours. O(n)

fn max_energy_boost(a: &[i64], b: &[i64]) -> i64 {
    // (a1, b1): the bests ending at the last hour; (a2, b2): the hour before
    let (mut a2, mut b2, mut a1, mut b1) = (0i64, 0i64, 0i64, 0i64);
    for i in 0..a.len() {
        let with_a = a1.max(b2) + a[i];
        let with_b = b1.max(a2) + b[i];
        a2 = a1;
        b2 = b1;
        a1 = with_a;
        b1 = with_b;
    }
    a1.max(b1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_drinks(n: usize, high: i64, seed: &mut i64) -> Vec<i64> {
    // n drinks of energy 1 to high; a value is drawn from two random
    // numbers, since one reaches only 32767
    (0..n)
        .map(|_| {
            let x = next_random(seed);
            let y = next_random(seed);
            1 + (x * 32768 + y) % high
        })
        .collect()
}

fn main() {
    // 36 pairs of 100000 hours, the constraints' most, energy 1 to
    // 100000, all drawn before any is answered
    let mut seed = 3259;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..36 {
        let a = random_drinks(100000, 100000, &mut seed);
        let b = random_drinks(100000, 100000, &mut seed);
        cases.push((a, b));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (a, b) in &cases {
        let best = max_energy_boost(a, b);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    println!("36 pairs of 100000 hours: energy sum {}, checksum {}", total, check);
}
