// Bench for LeetCode #3692: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3692 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// string of 100 lowercase letters, the
// constraint ceiling, each letter 'a' +
// draw % 26 after one LCG step, so each of
// the 26 letters occurs about 4 times and the
// majority group runs from 4 to 14 distinct
// characters, about 7 on average. Each case
// counts its letters into the 26-slot table,
// builds the group-size table, picks the
// majority group (most distinct, ties toward
// larger k) and collects it sorted;
// generation is inside the timed region for
// every implementation. The sink folds each
// result as fold(check, result length) then
// fold(check, char code) per character, where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20000 cases:
// checksum N".
//

fn majority_freq(s: &str) -> String {
    let n = s.chars().count();
    if n == 0 {
        return String::new();
    }
    let mut counts = [0i64; 26];
    let mut other: Vec<(char, i64)> =
        Vec::new();
    for c in s.chars() {
        let idx = c as i64 - 'a' as i64;
        if (0..26).contains(&idx) {
            counts[idx as usize] += 1;
        } else if let Some(pair) = other
            .iter_mut().find(|p| p.0 == c) {
            pair.1 += 1;
        } else {
            other.push((c, 1));
        }
    }
    let mut groups = vec![0i64; n + 1];
    for i in 0..26 {
        if counts[i] > 0 {
            groups[counts[i] as usize] += 1;
        }
    }
    for pair in other.iter() {
        groups[pair.1 as usize] += 1;
    }
    let mut best_k: i64 = 0;
    let mut best_size: i64 = 0;
    for k in 1..groups.len() {
        if groups[k] > best_size
                || (groups[k] == best_size
                    && groups[k] > 0) {
            best_size = groups[k];
            best_k = k as i64;
        }
    }
    let mut picked: Vec<char> = Vec::new();
    for i in 0..26 {
        if counts[i] == best_k {
            picked.push(
                (b'a' + i as u8) as char);
        }
    }
    for pair in other.iter() {
        if pair.1 == best_k {
            picked.push(pair.0);
        }
    }
    picked.sort();
    picked.iter().collect()
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3692;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut cs: Vec<char> = Vec::new();
        for _i in 0..100 {
            cs.push((b'a'
                + (next_random(&mut state)
                    % 26) as u8) as char);
        }
        let s: String = cs.iter().collect();
        let ans = majority_freq(&s);
        check = fold(check,
            ans.chars().count() as i64);
        for c in ans.chars() {
            check = fold(check, c as i64);
        }
    }
    println!("20000 cases: checksum {}", check);
}
