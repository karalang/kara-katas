// LeetCode #3435 bench -- Rust: the star arm
// (doubled sets enumerated by increasing size with
// Gosper's hack, Kahn acyclicity check on the
// singles) on 4000 cases from the LCG, each with
// 12..14 letters and 36 random length-2 words. The
// checksum folds in the vector count and every
// entry of every sorted vector. Generation is
// inside the timed region.

fn frequencies_of_shortest_supersequences(words: &[String]) -> Vec<Vec<i64>> {
    let mut present = [false; 26];
    for w in words {
        let b = w.as_bytes();
        present[(b[0] - 97) as usize] = true;
        present[(b[1] - 97) as usize] = true;
    }
    let mut letters: Vec<i64> = Vec::new();
    let mut index_of = [-1i64; 26];
    for c in 0..26 {
        if present[c] {
            index_of[c] = letters.len() as i64;
            letters.push(c as i64);
        }
    }
    let d = letters.len() as i64;
    let mut indeg = vec![0i64; letters.len()];
    let mut forced = 0i64;
    for w in words {
        let b = w.as_bytes();
        let u = index_of[(b[0] - 97) as usize];
        let v = index_of[(b[1] - 97) as usize];
        if u == v {
            forced |= 1 << u;
        } else {
            indeg[v as usize] |= 1 << u;
        }
    }
    let opt: Vec<i64> = (0..d).filter(|&i| forced >> i & 1 == 0).collect();
    let m = opt.len() as i64;
    for k in 0..=m {
        let mut results: Vec<Vec<i64>> = Vec::new();
        let mut mask = (1i64 << k) - 1;
        while mask < (1i64 << m) {
            let mut doubled = forced;
            for j in 0..m {
                if mask >> j & 1 == 1 {
                    doubled |= 1 << opt[j as usize];
                }
            }
            // Kahn peeling on the non-doubled letters.
            let mut alive = 0i64;
            for i in 0..d {
                if doubled >> i & 1 == 0 {
                    alive |= 1 << i;
                }
            }
            let mut acyclic = true;
            while alive != 0 {
                let mut progressed = false;
                for i in 0..d {
                    if alive >> i & 1 == 1 && indeg[i as usize] & alive == 0 {
                        alive -= 1 << i;
                        progressed = true;
                    }
                }
                if !progressed {
                    acyclic = false;
                    break;
                }
            }
            if acyclic {
                let mut vec = vec![0i64; 26];
                for (i, &c) in letters.iter().enumerate() {
                    vec[c as usize] = 1 + (doubled >> i & 1);
                }
                results.push(vec);
            }
            if k == 0 {
                break;
            }
            let c = mask & -mask;
            let r = mask + c;
            mask = (((r ^ mask) >> 2) / c) | r;
        }
        if !results.is_empty() {
            results.sort();
            return results;
        }
    }
    Vec::new()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let letters14: Vec<char> = "abcdefghijklmn".chars().collect();
    let mut seed: i64 = 3435;
    let mut check: i64 = 0;
    for _q in 0..4000 {
        let d = 12 + next_random(&mut seed) % 3;
        let mut words: Vec<String> = Vec::new();
        for _w in 0..36 {
            let mut word = String::new();
            word.push(letters14[(next_random(&mut seed) % d) as usize]);
            word.push(letters14[(next_random(&mut seed) % d) as usize]);
            words.push(word);
        }
        let ans = frequencies_of_shortest_supersequences(&words);
        check = (check * 131 + ans.len() as i64) % 1000000007;
        for v in &ans {
            for &x in v {
                check = (check * 131 + x) % 1000000007;
            }
        }
    }
    println!("4000 queries: checksum {}", check);
}
