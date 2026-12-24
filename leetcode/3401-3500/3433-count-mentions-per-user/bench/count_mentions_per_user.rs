// LeetCode #3433 bench -- Rust: the star arm
// (sort by timestamp with OFFLINE first at ties, a
// return-time array, a lazy ALL counter, HERE
// scanning return times) on 100 queries from the
// LCG, each 50 users and 1000 events generated in
// nondecreasing time with OFFLINE only for a user
// online then. The checksum folds in every count.
// Generation is inside the timed region.

fn count_mentions_per_user(number_of_users: i64, events: &[Vec<String>]) -> Vec<i64> {
    let mut ev: Vec<&Vec<String>> = events.iter().collect();
    ev.sort_by(|a, b| {
        let ta: i64 = a[1].parse().unwrap();
        let tb: i64 = b[1].parse().unwrap();
        if ta != tb {
            ta.cmp(&tb)
        } else if a[0] == b[0] {
            std::cmp::Ordering::Equal
        } else if a[0] == "OFFLINE" {
            std::cmp::Ordering::Less
        } else {
            std::cmp::Ordering::Greater
        }
    });
    let n = number_of_users as usize;
    let mut ans = vec![0i64; n];
    let mut back = vec![0i64; n];
    let mut all_lazy = 0i64;
    for e in ev {
        let t: i64 = e[1].parse().unwrap();
        if e[0] == "OFFLINE" {
            back[e[2].parse::<usize>().unwrap()] = t + 60;
        } else {
            for tok in e[2].split(' ') {
                if tok == "ALL" {
                    all_lazy += 1;
                } else if tok == "HERE" {
                    for i in 0..n {
                        if back[i] <= t {
                            ans[i] += 1;
                        }
                    }
                } else {
                    ans[tok[2..].parse::<usize>().unwrap()] += 1;
                }
            }
        }
    }
    for x in ans.iter_mut() {
        *x += all_lazy;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn gen_case(seed: &mut i64, users: i64, n_events: i64) -> Vec<Vec<String>> {
    let mut ev: Vec<Vec<String>> = Vec::new();
    let mut back = vec![0i64; users as usize];
    let mut t = 0i64;
    for _ in 0..n_events {
        t += next_random(seed) % 30;
        let kind = next_random(seed) % 4;
        let cand = next_random(seed) % users;
        let mtype = next_random(seed) % 3;
        let k = 1 + next_random(seed) % 3;
        let toks_all = [
            next_random(seed) % users,
            next_random(seed) % users,
            next_random(seed) % users,
        ];
        if kind == 0 && back[cand as usize] <= t {
            ev.push(vec!["OFFLINE".to_string(), t.to_string(), cand.to_string()]);
            back[cand as usize] = t + 60;
        } else {
            let mentions = if mtype == 0 {
                "ALL".to_string()
            } else if mtype == 1 {
                "HERE".to_string()
            } else {
                (0..k)
                    .map(|j| format!("id{}", toks_all[j as usize]))
                    .collect::<Vec<_>>()
                    .join(" ")
            };
            ev.push(vec!["MESSAGE".to_string(), t.to_string(), mentions]);
        }
    }
    ev
}

fn main() {
    let mut seed: i64 = 3433;
    let mut check: i64 = 0;
    for _q in 0..100 {
        let ev = gen_case(&mut seed, 50, 1000);
        let ans = count_mentions_per_user(50, &ev);
        for x in ans {
            check = (check * 131 + x + 1) % 1000000007;
        }
    }
    println!("100 queries: checksum {}", check);
}
