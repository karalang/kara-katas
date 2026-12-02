// LeetCode #1986 bench: ten sets of 14 tasks from 1 to 10, each with a
// session from the longest task to 15, drawn once; then 200 calls of
// the ★ arm, each on the set the checksum so far picks.

fn min_sessions(tasks: &[i64], session_time: i64) -> i64 {
    // over every set of tasks done, as a bit mask, the fewest sessions and
    // then the least time used in the last of them, which is all the next
    // task needs to know: it joins the last session if it fits, and opens
    // a new one if not
    let n = tasks.len();
    let full = 1usize << n;
    let mut sessions = vec![i64::MAX; full];
    let mut used = vec![0i64; full];
    sessions[0] = 1;
    for mask in 0..full {
        if sessions[mask] == i64::MAX {
            continue;
        }
        for i in 0..n {
            if (mask >> i) & 1 == 1 {
                continue;
            }
            let next = mask | (1 << i);
            let (s, u) = if used[mask] + tasks[i] <= session_time {
                (sessions[mask], used[mask] + tasks[i])
            } else {
                (sessions[mask] + 1, tasks[i])
            };
            if s < sessions[next] || (s == sessions[next] && u < used[next]) {
                sessions[next] = s;
                used[next] = u;
            }
        }
    }
    sessions[full - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1986;
    let mut sets: Vec<Vec<i64>> = Vec::new();
    let mut times: Vec<i64> = Vec::new();
    for _ in 0..10 {
        let tasks: Vec<i64> = (0..14).map(|_| 1 + next_random(&mut seed) % 10).collect();
        let longest = *tasks.iter().max().unwrap();
        times.push(longest + next_random(&mut seed) % (16 - longest));
        sets.push(tasks);
    }
    let mut check: i64 = 0;
    for _ in 0..200 {
        let k = (check % 10) as usize;
        check = (check * 31 + min_sessions(&sets[k], times[k])) % 1000000007;
    }
    println!("200 calls: checksum {}", check);
}
