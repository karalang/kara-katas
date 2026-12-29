// Bench for LeetCode #3632: the star
// arm on 10 queries, each an array of
// 20000 values (a fifth of the
// constraint ceiling, scaled down
// because the trie walk is 62 node
// steps per element) generated in the
// loop from the LCG seeded 3632 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// Each query first draws its k, then
// its values, every one of them (draw
// * 32768 + draw) % 1000000000 from
// two draws, so k and the values span
// the full constraint range.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + got %
// 1000000007) % 1000000007, reducing
// got first because answers run near
// 10^8, and prints "10 cases:
// checksum N".

fn trie_insert(child0: &mut Vec<i64>,
        child1: &mut Vec<i64>,
        cnt: &mut Vec<i64>, value: i64) {
    let mut node: usize = 0;
    cnt[node] += 1;
    let mut b: i64 = 30;
    while b >= 0 {
        let bit = (value >> b) & 1;
        if bit == 0 {
            if child0[node] == -1 {
                child0[node] = cnt.len() as i64;
                child0.push(-1);
                child1.push(-1);
                cnt.push(0);
            }
            node = child0[node] as usize;
        } else {
            if child1[node] == -1 {
                child1[node] = cnt.len() as i64;
                child0.push(-1);
                child1.push(-1);
                cnt.push(0);
            }
            node = child1[node] as usize;
        }
        cnt[node] += 1;
        b -= 1;
    }
}

fn trie_query(child0: &[i64], child1: &[i64],
        cnt: &[i64], pref: i64, k: i64) -> i64 {
    let mut node: i64 = 0;
    let mut total: i64 = 0;
    let mut b: i64 = 30;
    while b >= 0 && node != -1 {
        let n = node as usize;
        let pb = (pref >> b) & 1;
        let kb = (k >> b) & 1;
        if kb == 0 {
            let greater = if pb == 0 {
                child1[n]
            } else {
                child0[n]
            };
            if greater != -1 {
                total += cnt[greater as usize];
            }
            node = if pb == 0 {
                child0[n]
            } else {
                child1[n]
            };
        } else {
            node = if pb == 0 {
                child1[n]
            } else {
                child0[n]
            };
        }
        b -= 1;
    }
    if node != -1 {
        total += cnt[node as usize];
    }
    total
}

fn count_xor_subarrays(nums: &[i64],
        k: i64) -> i64 {
    let mut child0: Vec<i64> = vec![-1];
    let mut child1: Vec<i64> = vec![-1];
    let mut cnt: Vec<i64> = vec![0];
    trie_insert(&mut child0, &mut child1,
        &mut cnt, 0);
    let mut pref: i64 = 0;
    let mut ans: i64 = 0;
    for v in nums {
        pref = pref ^ *v;
        ans += trie_query(&child0, &child1,
            &cnt, pref, k);
        trie_insert(&mut child0, &mut child1,
            &mut cnt, pref);
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn draw_value(state: &mut i64) -> i64 {
    let hi = next_random(state);
    let lo = next_random(state);
    (hi * 32768 + lo) % 1000000000
}

fn main() {
    let mut state: i64 = 3632;
    let mut check: i64 = 0;
    for _q in 0..10 {
        let k = draw_value(&mut state);
        let mut nums: Vec<i64> =
            Vec::with_capacity(20000);
        for _i in 0..20000 {
            nums.push(draw_value(&mut state));
        }
        check = (check * 131
            + count_xor_subarrays(&nums, k)
                % 1000000007)
            % 1000000007;
    }
    println!("10 cases: checksum {}", check);
}
