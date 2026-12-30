// Bench for LeetCode #3703: the star arm on
// 2000 cases generated in the loop. The LCG
// seeded 3703 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state /
// 65536 -- continues across cases, and each
// case draws 2000 characters one at a time
// (draw % 2 == 0 gives '(', else ')', so
// runs form naturally) with k = 3 fixed;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer string with fold_str: first
// fold(check, len), then fold(acc, code)
// for each character code in order, where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "2000 cases:
// checksum N".
//


fn remove_substring(s: &[u8], k: i64)
        -> Vec<u8> {
    if k <= 0 {
        return s.to_vec();
    }
    let mut stack: Vec<(u8, i64)> = Vec::new();
    let mut i: usize = 0;
    while i < s.len() {
        let c = s[i];
        let mut count: i64 = 1;
        i += 1;
        while i < s.len() && s[i] == c {
            count += 1;
            i += 1;
        }
        if !stack.is_empty()
                && stack[stack.len() - 1].0 == c {
            let top = stack.len() - 1;
            stack[top].1 += count;
        } else {
            stack.push((c, count));
        }
        let mut reducing = true;
        while reducing {
            reducing = false;
            if stack.len() >= 2 {
                let top = stack.len() - 1;
                if stack[top].0
                        == stack[top - 1].0 {
                    stack[top - 1].1 +=
                        stack[top].1;
                    stack.pop();
                    reducing = true;
                } else if stack[top - 1].0 == b'('
                        && stack[top].0 == b')'
                        && stack[top - 1].1 >= k
                        && stack[top].1 >= k {
                    stack[top - 1].1 -= k;
                    stack[top].1 -= k;
                    if stack[top - 1].1 == 0 {
                        stack.remove(top - 1);
                    }
                    if !stack.is_empty()
                            && stack[stack.len()
                                - 1].1 == 0 {
                        stack.pop();
                    }
                    reducing = true;
                }
            }
        }
    }
    let mut out: Vec<u8> = Vec::new();
    for &(c, n) in stack.iter() {
        for _t in 0..n {
            out.push(c);
        }
    }
    out
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn fold_str(check: i64, s: &[u8]) -> i64 {
    let mut acc = fold(check, s.len() as i64);
    for &c in s.iter() {
        acc = fold(acc, c as i64);
    }
    acc
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3703;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let mut s: Vec<u8> = Vec::new();
        for _t in 0..2000 {
            if next_random(&mut state) % 2 == 0 {
                s.push(b'(');
            } else {
                s.push(b')');
            }
        }
        check = fold_str(check,
            &remove_substring(&s, 3));
    }
    println!("2000 cases: checksum {}", check);
}
