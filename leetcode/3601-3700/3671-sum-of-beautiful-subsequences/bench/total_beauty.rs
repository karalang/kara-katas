// Bench for LeetCode #3671: the star arm on 3
// cases generated in the loop. Each case is 10000
// elements -- the length ceiling -- drawn from
// the LCG seeded 3671, state = (state *
// 1103515245 + 12345) % 2147483648, each element
// state % 70000 + 1 after one LCG step, so values
// span the whole 1..70000 range, continuing
// across cases. Each case runs the full star arm:
// phi sieve to the largest element, divisor
// buckets, and a Fenwick count per bucket.
// Generation is inside the timed region for every
// implementation. The sink folds every answer as
// check = (check * 131 + ans) % 1000000007 and
// prints "3 cases: checksum N".
//

fn total_beauty(nums: &[i64]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let m = *nums.iter().max().unwrap();
    let mut phi: Vec<i64> = (0..=m).collect();
    for p in 2..=m {
        if phi[p as usize] == p {
            let mut multiple = p;
            while multiple <= m {
                phi[multiple as usize] -=
                    phi[multiple as usize] / p;
                multiple += p;
            }
        }
    }
    let mut buckets: Vec<Vec<i64>> =
        vec![Vec::new(); (m + 1) as usize];
    for &v in nums {
        let mut d: i64 = 1;
        while d * d <= v {
            if v % d == 0 {
                buckets[d as usize].push(v / d);
                if d * d != v {
                    buckets[(v / d) as usize]
                        .push(d);
                }
            }
            d += 1;
        }
    }
    let mut ans: i64 = 0;
    for g in 1..=m {
        if buckets[g as usize].is_empty() {
            continue;
        }
        let limit = m / g;
        let mut bit: Vec<i64> =
            vec![0; (limit + 2) as usize];
        let mut total: i64 = 0;
        for &v in &buckets[g as usize] {
            let mut prefix: i64 = 0;
            let mut i = v - 1;
            while i > 0 {
                prefix = (prefix
                    + bit[i as usize])
                    % 1000000007;
                i -= i & -i;
            }
            let dp = (1 + prefix) % 1000000007;
            total = (total + dp) % 1000000007;
            let mut j = v;
            while j <= limit {
                bit[j as usize] =
                    (bit[j as usize] + dp)
                        % 1000000007;
                j += j & -j;
            }
        }
        ans = (ans + phi[g as usize] * total)
            % 1000000007;
    }
    ans
}

fn main() {
    let mut state: i64 = 3671;
    let mut check: i64 = 0;
    for _case in 0..3 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..10000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 70000 + 1);
        }
        let ans = total_beauty(&nums);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("3 cases: checksum {}", check);
}
