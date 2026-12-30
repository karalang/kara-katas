// Bench for LeetCode #3680: the star arm
// generating the n = 50 schedule -- the size
// ceiling, 2450 matches -- 400 times. Each
// case runs the full star arm, the
// circle-method rounds with the
// disjoint-first boundary rule and the home
// and away legs, then validates the schedule
// (all ordered pairs once, no team on
// consecutive days) and checksums it match by
// match as c = (c * 131 + home * 64 + away) %
// 1000000007. The sink folds each case's
// validity * 10000 + length and then its
// schedule checksum, check = (check * 131 +
// code) % 1000000007, and prints "400 cases:
// checksum N". Generation, validation and
// checksumming are inside the timed region
// for every implementation, and every mirror
// replicates the star arm exactly, so the
// schedule checksum pins the schedule itself,
// not just its validity.
//

fn generate_schedule(n: i64) -> Vec<Vec<i64>> {
    if n <= 4 {
        return Vec::new();
    }
    let big_n = if n % 2 == 1 { n + 1 } else { n };
    let mut rounds: Vec<Vec<Vec<i64>>> = Vec::new();
    for r in 0..big_n - 1 {
        let mut round: Vec<Vec<i64>> = Vec::new();
        if r < n && big_n - 1 < n {
            round.push(vec![r, big_n - 1]);
        }
        for k in 1..big_n / 2 {
            let a = (r + k) % (big_n - 1);
            let b = (r - k + big_n - 1) % (big_n - 1);
            if a < n && b < n {
                round.push(vec![a, b]);
            }
        }
        rounds.push(round);
    }
    let mut schedule: Vec<Vec<i64>> = Vec::new();
    for leg in 0..2 {
        let order: Vec<i64> = if n == 5 && leg == 0 {
            vec![0, 2, 1, 3, 4]
        } else if n == 5 {
            vec![1, 0, 3, 2, 4]
        } else {
            (0..rounds.len() as i64).collect()
        };
        for ri in order {
            let mut matches: Vec<Vec<i64>> = Vec::new();
            for m in &rounds[ri as usize] {
                if leg == 0 {
                    matches.push(vec![m[0], m[1]]);
                } else {
                    matches.push(vec![m[1], m[0]]);
                }
            }
            let mut start: usize = 0;
            if !schedule.is_empty() {
                let p = schedule[schedule.len() - 1][0];
                let q = schedule[schedule.len() - 1][1];
                while matches[start][0] == p
                    || matches[start][0] == q
                    || matches[start][1] == p
                    || matches[start][1] == q
                {
                    start += 1;
                }
            }
            for offset in 0..matches.len() {
                let idx = if offset == 0 {
                    start
                } else if offset <= start {
                    offset - 1
                } else {
                    offset
                };
                schedule.push(matches[idx].clone());
            }
        }
    }
    schedule
}

fn valid_schedule(n: i64, schedule: &[Vec<i64>]) -> i64 {
    if n <= 4 {
        return if schedule.is_empty() { 1 } else { 0 };
    }
    if schedule.len() as i64 != n * (n - 1) {
        return 0;
    }
    let mut seen: Vec<i64> = vec![0; (n * n) as usize];
    for i in 0..schedule.len() {
        if schedule[i].len() != 2 {
            return 0;
        }
        let a = schedule[i][0];
        let b = schedule[i][1];
        if a < 0
            || a >= n
            || b < 0
            || b >= n
            || a == b
            || seen[(a * n + b) as usize] == 1
        {
            return 0;
        }
        seen[(a * n + b) as usize] = 1;
        if i > 0 {
            let p = schedule[i - 1][0];
            let q = schedule[i - 1][1];
            if a == p || a == q || b == p || b == q {
                return 0;
            }
        }
    }
    1
}

fn schedule_checksum(schedule: &[Vec<i64>]) -> i64 {
    let mut c: i64 = 0;
    for m in schedule {
        c = (c * 131 + m[0] * 64 + m[1]) % 1000000007;
    }
    c
}

fn main() {
    let mut check: i64 = 0;
    for _case in 0..400 {
        let schedule = generate_schedule(50);
        let code = valid_schedule(50, &schedule) * 10000
            + schedule.len() as i64;
        check = (check * 131 + code) % 1000000007;
        check = (check * 131 + schedule_checksum(&schedule))
            % 1000000007;
    }
    println!("400 cases: checksum {}", check);
}
