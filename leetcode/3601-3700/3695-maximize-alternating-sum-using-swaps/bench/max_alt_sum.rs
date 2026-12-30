// Bench for LeetCode #3695: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3695 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case has
// n = 2000 values in 1..1000000000, each from
// two draws as 1 + (hi * 32768 + lo) %
// 1000000000, then 2000 swap pairs with
// endpoints uniform in 0..1999, so the swap
// graph has one giant component plus
// singletons and small components. Each case
// union-finds the components, sorts the
// (root, value) pairs, and scans the segments
// adding each component's largest
// even-position-count values and subtracting
// the rest; generation is inside the timed
// region for every implementation. The sink
// folds each answer as fold(check, answer),
// where fold(check, v) = (check * 131 +
// ((v % 1000000007) + 1000000007) %
// 1000000007) % 1000000007 -- the inner
// normalization keeps negative answers
// folding identically in every mirror -- and
// prints "200 cases: checksum N".
//

fn find_root(parent: &mut [i64], x0: i64) -> i64 {
    let mut x = x0;
    while parent[x as usize] != x {
        parent[x as usize] =
            parent[parent[x as usize] as usize];
        x = parent[x as usize];
    }
    x
}

fn max_alt_sum(nums: &[i64],
        swaps: &[(i64, i64)]) -> i64 {
    let n = nums.len() as i64;
    if n == 0 {
        return 0;
    }
    let mut parent: Vec<i64> = (0..n).collect();
    let mut size = vec![1i64; n as usize];
    for &(u, v) in swaps {
        if u >= 0 && u < n && v >= 0 && v < n {
            let mut ru = find_root(&mut parent, u);
            let mut rv = find_root(&mut parent, v);
            if ru != rv {
                if size[ru as usize]
                        < size[rv as usize] {
                    std::mem::swap(&mut ru, &mut rv);
                }
                parent[rv as usize] = ru;
                size[ru as usize] +=
                    size[rv as usize];
            }
        }
    }
    let mut even_cnt = vec![0i64; n as usize];
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    for i in 0..n {
        let r = find_root(&mut parent, i);
        if i % 2 == 0 {
            even_cnt[r as usize] += 1;
        }
        pairs.push((r, nums[i as usize]));
    }
    pairs.sort();
    let mut ans: i64 = 0;
    let mut i: i64 = 0;
    while i < n {
        let mut j = i;
        while j < n
                && pairs[j as usize].0
                    == pairs[i as usize].0 {
            j += 1;
        }
        let threshold = j
            - even_cnt[pairs[i as usize].0 as usize];
        for k in i..j {
            if k >= threshold {
                ans += pairs[k as usize].1;
            } else {
                ans -= pairs[k as usize].1;
            }
        }
        i = j;
    }
    ans
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131
        + ((val % 1000000007) + 1000000007)
            % 1000000007)
        % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3695;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..2000 {
            let hi = next_random(&mut state);
            let lo = next_random(&mut state);
            nums.push(1 + (hi * 32768 + lo)
                % 1000000000);
        }
        let mut swaps: Vec<(i64, i64)> =
            Vec::new();
        for _i in 0..2000 {
            let u = next_random(&mut state) % 2000;
            let v = next_random(&mut state) % 2000;
            swaps.push((u, v));
        }
        check = fold(check,
            max_alt_sum(&nums, &swaps));
    }
    println!("200 cases: checksum {}", check);
}
