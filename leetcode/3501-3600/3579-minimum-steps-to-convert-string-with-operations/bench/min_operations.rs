// Bench for LeetCode #3579: the star
// arm on 40 cases of n = 100 (the
// constraint ceiling), generated in
// the loop from the LCG (seed 3579,
// continuing across cases): each word
// is 100 letters drawn uniform over
// a-z, word1 first, then word2.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + got %
// 1000000007) % 1000000007 and prints
// "40 cases: checksum N".

fn min_operations(word1: &str,
        word2: &str) -> i64 {
    let a: Vec<i64> = word1.chars()
        .map(|c| c as i64 - 97).collect();
    let b: Vec<i64> = word2.chars()
        .map(|c| c as i64 - 97).collect();
    let n = a.len();
    let mut dp: Vec<i64> =
        vec![1000000; n + 1];
    dp[0] = 0;
    let mut wait: Vec<i64> = vec![0; 676];
    let mut touched: Vec<usize> = Vec::new();
    let mut rwait: Vec<i64> = vec![0; 676];
    let mut rtouched: Vec<usize> =
        Vec::new();
    for l in 0..n {
        let mut mism: i64 = 0;
        let mut pairs: i64 = 0;
        for r in l + 1..n + 1 {
            let i = r - 1;
            if a[i] != b[i] {
                mism += 1;
                let rev =
                    (b[i] * 26 + a[i]) as usize;
                if wait[rev] > 0 {
                    wait[rev] -= 1;
                    pairs += 1;
                } else {
                    let cell =
                        (a[i] * 26 + b[i])
                            as usize;
                    if wait[cell] == 0 {
                        touched.push(cell);
                    }
                    wait[cell] += 1;
                }
            }
            let mut best = mism - pairs;
            if best > 1 {
                let mut rmism: i64 = 0;
                let mut rpairs: i64 = 0;
                for t in l..r {
                    let x = a[l + r - 1 - t];
                    let y = b[t];
                    if x != y {
                        rmism += 1;
                        let rev = (y * 26 + x)
                            as usize;
                        if rwait[rev] > 0 {
                            rwait[rev] -= 1;
                            rpairs += 1;
                        } else {
                            let cell =
                                (x * 26 + y)
                                    as usize;
                            if rwait[cell] == 0 {
                                rtouched
                                    .push(cell);
                            }
                            rwait[cell] += 1;
                        }
                        if 1 + rmism - rpairs
                                >= best {
                            break;
                        }
                    }
                }
                let rcost =
                    1 + rmism - rpairs;
                if rcost < best {
                    best = rcost;
                }
                for &cell in &rtouched {
                    rwait[cell] = 0;
                }
                rtouched.clear();
            }
            let cand = dp[l] + best;
            if cand < dp[r] {
                dp[r] = cand;
            }
        }
        for &cell in &touched {
            wait[cell] = 0;
        }
        touched.clear();
    }
    dp[n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3579;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut word1 = String::new();
        for _i in 0..100 {
            word1.push(char::from_u32(
                (97 + next_random(&mut seed)
                    % 26) as u32).unwrap());
        }
        let mut word2 = String::new();
        for _i in 0..100 {
            word2.push(char::from_u32(
                (97 + next_random(&mut seed)
                    % 26) as u32).unwrap());
        }
        let got =
            min_operations(&word1, &word2);
        check = (check * 131
            + got % 1000000007) % 1000000007;
    }
    println!("40 cases: checksum {}", check);
}
