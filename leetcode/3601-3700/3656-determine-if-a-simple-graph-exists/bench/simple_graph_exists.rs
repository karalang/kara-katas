// Bench for LeetCode #3656: the star
// arm on 60 cases generated in the
// loop. Each case has n = 20000
// degrees drawn from the LCG seeded
// 3656 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state
// / 65536 -- continuing across cases,
// each degree draw % 1000. If a case's
// degree sum is odd, its first degree
// is bumped by one during generation,
// so no case exits early on parity:
// every case pays the descending sort
// and the full Erdos-Gallai scan, and
// in fact every case is graphical
// (degrees capped at 1000 on 20000
// vertices leave every inequality
// slack), so the sink folds sixty 1s.
// Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + (ans ? 1 : 0)) %
// 1000000007 and prints "60 cases:
// checksum N".

fn simple_graph_exists(degrees: &[i64])
        -> bool {
    let n = degrees.len() as i64;
    let mut total: i64 = 0;
    for &x in degrees {
        if x < 0 {
            return false;
        }
        total += x;
    }
    if total % 2 != 0 {
        return false;
    }
    let mut d: Vec<i64> = degrees.to_vec();
    d.sort_by(|a, b| b.cmp(a));
    let mut lhs: i64 = 0;
    let mut suffix1 = total;
    let mut suffix2: i64 = 0;
    let mut i = n - 1;
    for k in 1..n + 1 {
        lhs += d[(k - 1) as usize];
        suffix1 -= d[(k - 1) as usize];
        while i >= 0 && d[i as usize] < k {
            suffix2 += d[i as usize];
            i -= 1;
        }
        let rhs = if i - k + 1 > 0 {
            k * (k - 1) + (i - k + 1) * k
                + suffix2
        } else {
            k * (k - 1) + suffix1
        };
        if lhs > rhs {
            return false;
        }
    }
    true
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3656;
    let mut check: i64 = 0;
    for _case in 0..60 {
        let mut degrees: Vec<i64> = Vec::new();
        let mut total: i64 = 0;
        for _i in 0..20000 {
            let d = next_random(&mut state)
                % 1000;
            total += d;
            degrees.push(d);
        }
        if total % 2 != 0 {
            degrees[0] += 1;
        }
        let ans = simple_graph_exists(&degrees);
        let bit = if ans { 1 } else { 0 };
        check = (check * 131 + bit)
            % 1000000007;
    }
    println!("60 cases: checksum {}", check);
}
