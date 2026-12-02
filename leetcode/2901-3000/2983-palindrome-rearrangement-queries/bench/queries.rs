// LeetCode #2983: Palindrome Rearrangement Queries -- the bench twin of
// queries.kara: the string folded in half, prefix counts per letter, and
// each query's two pools checked against what the lone free sides ask.

fn count_in(pre: &Vec<Vec<i64>>, letter: usize, lo: i64, hi: i64) -> i64 {
    if lo > hi { 0 } else { pre[letter][(hi + 1) as usize] - pre[letter][lo as usize] }
}

fn outside(lo: i64, hi: i64, cut_lo: i64, cut_hi: i64) -> Vec<(i64, i64)> {
    if cut_hi < lo || cut_lo > hi {
        return vec![(lo, hi)];
    }
    let mut parts = Vec::new();
    if lo < cut_lo {
        parts.push((lo, cut_lo - 1));
    }
    if cut_hi < hi {
        parts.push((cut_hi + 1, hi));
    }
    parts
}

fn can_make_palindrome_queries(s: &[u8], queries: &Vec<Vec<i64>>) -> Vec<bool> {
    let n = s.len();
    let m = n / 2;
    let left: Vec<usize> = (0..m).map(|i| (s[i] - b'a') as usize).collect();
    let right: Vec<usize> = (0..m).map(|i| (s[n - 1 - i] - b'a') as usize).collect();
    let mut pre_left = vec![vec![0i64; m + 1]; 26];
    let mut pre_right = vec![vec![0i64; m + 1]; 26];
    let mut differ = vec![0i64; m + 1];
    for i in 0..m {
        for c in 0..26 {
            pre_left[c][i + 1] = pre_left[c][i];
            pre_right[c][i + 1] = pre_right[c][i];
        }
        pre_left[left[i]][i + 1] += 1;
        pre_right[right[i]][i + 1] += 1;
        differ[i + 1] = differ[i] + if left[i] != right[i] { 1 } else { 0 };
    }
    let mismatched = |lo: i64, hi: i64| if lo > hi { 0 } else { differ[(hi + 1) as usize] - differ[lo as usize] };
    let n = n as i64;
    let mut answers = Vec::new();
    for q in queries {
        let (a, bb) = (q[0], q[1]);
        let (c, d) = (n - 1 - q[3], n - 1 - q[2]);
        let shared = mismatched(a.max(c), bb.min(d));
        let mut ok = mismatched(a, bb) + mismatched(c, d) - shared == differ[m];
        let only_left = outside(a, bb, c, d);
        let only_right = outside(c, d, a, bb);
        for letter in 0..26 {
            if !ok {
                break;
            }
            let pool_left = count_in(&pre_left, letter, a, bb);
            let pool_right = count_in(&pre_right, letter, c, d);
            let ask_left: i64 = only_left.iter().map(|&(lo, hi)| count_in(&pre_right, letter, lo, hi)).sum();
            let ask_right: i64 = only_right.iter().map(|&(lo, hi)| count_in(&pre_left, letter, lo, hi)).sum();
            ok = ask_left <= pool_left && ask_right <= pool_right && pool_left - ask_left == pool_right - ask_right;
        }
        answers.push(ok);
    }
    answers
}

static mut SEED: i64 = 2983;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn near_palindrome(n: i64, alphabet: i64, flips: i64) -> Vec<u8> {
    let m = n / 2;
    let mut b = vec![97u8; n as usize];
    for i in 0..m {
        let c = (97 + next_random() % alphabet) as u8;
        b[i as usize] = c;
        b[(n - 1 - i) as usize] = c;
    }
    for half in 0..2 {
        let lo = half * m + next_random() % m;
        let hi = lo + next_random() % (half * m + m - lo);
        let mut i = hi;
        while i > lo {
            let j = lo + next_random() % (i - lo + 1);
            b.swap(i as usize, j as usize);
            i -= 1;
        }
    }
    for _ in 0..flips {
        let at = next_random() % n;
        b[at as usize] = (97 + next_random() % alphabet) as u8;
    }
    b
}

fn some_queries(n: i64, k: i64) -> Vec<Vec<i64>> {
    let m = n / 2;
    let mut queries = Vec::new();
    for _ in 0..k {
        let a = next_random() % m;
        let b = a + next_random() % (m - a);
        let c = m + next_random() % m;
        let d = c + next_random() % (n - c);
        queries.push(vec![a, b, c, d]);
    }
    queries
}

fn main() {
    let (count, rounds) = (5, 2i64);
    let mut cases = Vec::new();
    for _ in 0..count {
        let s = near_palindrome(100000, 3, 0);
        let queries = some_queries(100000, 100000);
        cases.push((s, queries));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (s, queries) in &cases {
            for x in can_make_palindrome_queries(s, queries) {
                check = (check * 31 + if x { 2 } else { 1 } + round) % 1000000007;
            }
        }
    }
    println!("{} strings of 100000 letters with 100000 queries, {} rounds: checksum {}", count, rounds, check);
}
