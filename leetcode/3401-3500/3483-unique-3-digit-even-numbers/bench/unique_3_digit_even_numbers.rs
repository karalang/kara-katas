// LeetCode #3483 bench -- Rust: the star arm (a
// frequency table over digit values, borrowed from
// and restored as the hundreds 1..9, tens 0..9 and
// even units digits are chosen) on 80000 random digit
// arrays of length 10 from the LCG, each digit 0..9.
// The checksum folds in each answer.

fn total_numbers(digits: &[i64]) -> i64 {
    let mut freq: Vec<i64> = vec![0; 10];
    for &d in digits {
        freq[d as usize] += 1;
    }
    let mut ans: i64 = 0;
    for h in 1..10usize {
        if freq[h] > 0 {
            freq[h] -= 1;
            for t in 0..10usize {
                if freq[t] > 0 {
                    freq[t] -= 1;
                    for u in (0..10usize).step_by(2) {
                        if freq[u] > 0 {
                            ans += 1;
                        }
                    }
                    freq[t] += 1;
                }
            }
            freq[h] += 1;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3483;
    let mut check: i64 = 0;
    for _case in 0..80000 {
        let mut digits: Vec<i64> = Vec::new();
        for _i in 0..10 {
            digits.push(next_random(&mut seed) % 10);
        }
        check = (check * 131 + total_numbers(&digits)) % 1000000007;
    }
    println!("80000 random cases: checksum {}", check);
}
