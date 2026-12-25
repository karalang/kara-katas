// Bench for LeetCode #3589: the star arm (sieve to the
// largest value, prime positions and values,
// a sliding window over the prime subsequence
// held by two monotonic deques, and gap-prefix
// contributions per last prime) on 20 cases of
// n = 50000 (the constraint ceiling) with
// k = 2000, generated in the loop from the LCG
// (seed 3589, continuing across cases): each
// value combines two draws as (hi * 32768 +
// lo) % 50000 + 1, so about a tenth of the
// values are prime and the k = 2000 window over
// their values keeps advancing. Generation is
// inside the timed region for every
// implementation, and so is the sieve inside
// count_prime_gap_balanced, which runs once
// per case. The sink folds every answer as
// check = (check * 131 + got) % 1000000007
// and prints "20 cases: checksum N".

fn sieve(maxv: i64) -> Vec<bool> {
    let mut is_prime =
        vec![true; (maxv + 1) as usize];
    is_prime[0] = false;
    if maxv >= 1 {
        is_prime[1] = false;
    }
    let mut i: i64 = 2;
    while i * i <= maxv {
        if is_prime[i as usize] {
            let mut j = i * i;
            while j <= maxv {
                is_prime[j as usize] = false;
                j += i;
            }
        }
        i += 1;
    }
    is_prime
}

fn count_prime_gap_balanced(nums: &[i64],
        k: i64) -> i64 {
    if nums.len() < 2 || k < 0 {
        return 0;
    }
    let mut maxv: i64 = 2;
    for &x in nums {
        if x > maxv {
            maxv = x;
        }
    }
    let is_prime = sieve(maxv);
    let mut pos: Vec<i64> = Vec::new();
    let mut val: Vec<i64> = Vec::new();
    for (i, &x) in nums.iter().enumerate() {
        if x >= 2 && is_prime[x as usize] {
            pos.push(i as i64);
            val.push(x);
        }
    }
    let m = pos.len() as i64;
    if m < 2 {
        return 0;
    }
    let mut pref: Vec<i64> = vec![0];
    for i in 0..m {
        let prev = if i == 0 {
            -1
        } else {
            pos[(i - 1) as usize]
        };
        pref.push(pref[i as usize]
            + pos[i as usize] - prev);
    }
    let mut min_dq: Vec<i64> = Vec::new();
    let mut max_dq: Vec<i64> = Vec::new();
    let mut min_head: i64 = 0;
    let mut max_head: i64 = 0;
    let mut left: i64 = 0;
    let mut ans: i64 = 0;
    for r in 0..m {
        while (min_dq.len() as i64) > min_head
                && val[*min_dq.last().unwrap()
                    as usize]
                    >= val[r as usize] {
            min_dq.pop();
        }
        min_dq.push(r);
        while (max_dq.len() as i64) > max_head
                && val[*max_dq.last().unwrap()
                    as usize]
                    <= val[r as usize] {
            max_dq.pop();
        }
        max_dq.push(r);
        while val[max_dq[max_head as usize]
                as usize]
                - val[min_dq[min_head as usize]
                    as usize] > k {
            if min_dq[min_head as usize]
                    == left {
                min_head += 1;
            }
            if max_dq[max_head as usize]
                    == left {
                max_head += 1;
            }
            left += 1;
        }
        if r >= 1 && left <= r - 1 {
            let right_gap = (if r + 1 < m {
                pos[(r + 1) as usize]
            } else {
                nums.len() as i64
            }) - pos[r as usize];
            ans += right_gap
                * (pref[r as usize]
                    - pref[left as usize]);
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3589;
    let mut check: i64 = 0;
    for _c in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..50000 {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            nums.push((hi * 32768 + lo)
                % 50000 + 1);
        }
        let got =
            count_prime_gap_balanced(&nums, 2000);
        check = (check * 131 + got)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
