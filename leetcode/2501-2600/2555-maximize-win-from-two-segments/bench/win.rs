// LeetCode #2555 bench, Rust: the ★ arm (a sliding window plus the best
// window ending before it) over 40 cases of 10^5 prizes, 10 passes.

fn maximize_win(prizes: &[i64], k: i64) -> i64 {
    let n = prizes.len();
    let mut best = vec![0i64; n + 1];
    let mut answer = 0;
    let mut left = 0;
    for right in 0..n {
        while prizes[right] - prizes[left] > k {
            left += 1;
        }
        let window = (right - left + 1) as i64;
        answer = answer.max(window + best[left]);
        best[right + 1] = best[right].max(window);
    }
    answer
}

fn main() {
    let mut seed: i64 = 2555;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let cases: Vec<Vec<i64>> = (0..40)
        .map(|_| {
            let mut prizes: Vec<i64> = (0..100000)
                .map(|_| {
                    let a = next_random();
                    (a * 32768 + next_random()) % 1000000000 + 1
                })
                .collect();
            prizes.sort_unstable();
            prizes
        })
        .collect();
    let n = cases.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        let k = 5000 + pass * 20000;
        for i in 0..n {
            let a = maximize_win(&cases[((start + i) % n) as usize], k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    println!("10 passes over 40 cases of 100000 prizes: checksum {check}");
}
