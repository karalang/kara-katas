// LeetCode #3352 -- the bench in Rust, the ★ arm: the operations each
// count of 1 bits needs to reach 1, binomials by Pascal's rule, and a
// walk along the bits of s adding `C(rest, c - ones)` at each 1 for the
// counts c that reach 1 in fewer than k operations.

const MOD: i64 = 1000000007;

fn count_k_reducible_numbers(s: &str, k: i64) -> i64 {
    let bits = s.as_bytes();
    let n = bits.len();
    let mut steps = vec![0i64; n + 1];
    for c in 2..n + 1 {
        steps[c] = steps[c.count_ones() as usize] + 1;
    }
    let mut choose = vec![vec![0i64; n + 1]; n + 1];
    for r in 0..n + 1 {
        choose[r][0] = 1;
        for j in 1..r + 1 {
            choose[r][j] = (choose[r - 1][j - 1] + choose[r - 1][j]) % MOD;
        }
    }
    let mut answer = 0;
    let mut ones = 0;
    for i in 0..n {
        if bits[i] == b'1' {
            let rest = n - 1 - i;
            for c in ones.max(1)..n + 1 {
                if steps[c] < k && c - ones <= rest {
                    answer = (answer + choose[rest][c - ones]) % MOD;
                }
            }
            ones += 1;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 80 strings of 800 digits, the constraints' most, all drawn before any
    // is answered: a 1 and then random digits, with k from 1 to 5 by turns
    let mut seed: i64 = 3352;
    let mut cases: Vec<(String, i64)> = Vec::new();
    for i in 0..80 {
        let mut s = String::from("1");
        for _ in 1..800 {
            s.push(if next_random(&mut seed) % 2 == 1 { '1' } else { '0' });
        }
        cases.push((s, 1 + i % 5));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (s, k) in &cases {
        let got = count_k_reducible_numbers(s, *k);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("{} strings of 800 digits: sum {}, checksum {}", cases.len(), total, check);
}
