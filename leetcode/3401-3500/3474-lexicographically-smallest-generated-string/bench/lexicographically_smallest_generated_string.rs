// LeetCode #3474 bench -- Rust: the star arm (all 'a',
// T windows written and marked fixed, an F window that
// still equals str2 broken at its rightmost unfixed
// byte) on 12 cases of n = 10000, m = 200, cycling
// three shapes so every branch does real work: all-F
// against all-'a' (every F window matches until a flip
// breaks it), alternating T/F against "ab" repeated
// (T windows written, F windows mismatching at once),
// and all-T against all-'a' (every window written).
// The checksum folds in each answer's length and bytes.

fn generate_string(str1: &[u8], str2: &[u8]) -> Vec<u8> {
    let n = str1.len();
    let m = str2.len();
    let mut ans = vec![b'a'; n + m - 1];
    let mut fixed = vec![false; n + m - 1];
    for i in 0..n {
        if str1[i] == b'T' {
            for j in 0..m {
                if fixed[i + j] && ans[i + j] != str2[j] {
                    return Vec::new();
                }
                ans[i + j] = str2[j];
                fixed[i + j] = true;
            }
        }
    }
    for i in 0..n {
        if str1[i] == b'F' {
            let mut same = true;
            for j in 0..m {
                if ans[i + j] != str2[j] {
                    same = false;
                    break;
                }
            }
            if same {
                let mut flipped = false;
                let mut j = i + m;
                while j > i {
                    j -= 1;
                    if !fixed[j] {
                        ans[j] = b'b';
                        flipped = true;
                        break;
                    }
                }
                if !flipped {
                    return Vec::new();
                }
            }
        }
    }
    ans
}

fn fold_answer(check: i64, ans: &[u8]) -> i64 {
    let mut c = (check * 131 + ans.len() as i64) % 1000000007;
    for &byte in ans {
        c = (c * 131 + byte as i64) % 1000000007;
    }
    c
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..12 {
        let str1: Vec<u8> = if c % 3 == 0 {
            vec![b'F'; 10000]
        } else if c % 3 == 1 {
            b"TF".repeat(5000)
        } else {
            vec![b'T'; 10000]
        };
        let str2: Vec<u8> = if c % 3 == 1 {
            b"ab".repeat(100)
        } else {
            vec![b'a'; 200]
        };
        check = fold_answer(check, &generate_string(&str1, &str2));
    }
    println!("12 cases: checksum {}", check);
}
