// Bench for LeetCode #3605: the
// star arm on 8 cases generated in
// the loop. Each case has n =
// 20000 values drawn from the LCG
// seeded 3605 -- state = (state *
// 1103515245 + 12345) %
// 2147483648, draw = state / 65536
// -- continuing across cases.
// First max_c is drawn uniform in
// 0..2000. Then each value is
// 1 + (draw * 32768 + draw) %
// 1000000000, two draws per
// element, so values lie in
// 1..1000000000. Generation is
// inside the timed region for
// every implementation. The sink
// folds every answer as check =
// (check * 131 + ans) % 1000000007
// and prints "8 cases: checksum
// N".

fn star_gcd(a0: i64, b0: i64) -> i64 {
    let mut a = if a0 < 0 { -a0 }
        else { a0 };
    let mut b = if b0 < 0 { -b0 }
        else { b0 };
    while b != 0 {
        let t = a % b;
        a = b;
        b = t;
    }
    a
}

fn star_feasible(st: &[Vec<i64>],
        logs: &[i64], n: i64,
        max_c: i64, k: i64) -> bool {
    if k >= n {
        return true;
    }
    let len = k + 1;
    let j = logs[len as usize] as usize;
    let span = 1i64 << j;
    let mut used: i64 = 0;
    let mut last: i64 = -1;
    for l in 0..n - k {
        if last >= l {
            continue;
        }
        let g = star_gcd(st[j][l as usize],
            st[j][(l + len - span) as usize]);
        if g >= 2 {
            used += 1;
            if used > max_c {
                return false;
            }
            last = l + k;
        }
    }
    true
}

fn min_stable(nums: &[i64],
        max_c: i64) -> i64 {
    let n = nums.len() as i64;
    if n == 0 {
        return 0;
    }
    let budget = if max_c < 0 { 0 }
        else { max_c };
    let mut logs: Vec<i64> =
        vec![0; (n + 1) as usize];
    for i in 2..n + 1 {
        logs[i as usize] =
            logs[(i / 2) as usize] + 1;
    }
    let mut st: Vec<Vec<i64>> =
        vec![nums.to_vec()];
    let mut j: i64 = 1;
    while (1i64 << j) <= n {
        let span = 1i64 << j;
        let half = span / 2;
        let mut row: Vec<i64> = Vec::new();
        for i in 0..n - span + 1 {
            row.push(star_gcd(
                st[(j - 1) as usize]
                    [i as usize],
                st[(j - 1) as usize]
                    [(i + half) as usize]));
        }
        st.push(row);
        j += 1;
    }
    let mut lo: i64 = 0;
    let mut hi: i64 = n;
    let mut ans: i64 = n;
    while lo <= hi {
        let mid = lo + (hi - lo) / 2;
        if star_feasible(&st, &logs, n,
                budget, mid) {
            ans = mid;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let n: i64 = 20000;
    let mut state: i64 = 3605;
    let mut check: i64 = 0;
    for _case in 0..8 {
        let max_c = next_random(&mut state)
            % 2001;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..n {
            let hi = next_random(&mut state);
            let lo = next_random(&mut state);
            nums.push(1
                + (hi * 32768 + lo)
                    % 1000000000);
        }
        let ans = min_stable(&nums, max_c);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("8 cases: checksum {}", check);
}
