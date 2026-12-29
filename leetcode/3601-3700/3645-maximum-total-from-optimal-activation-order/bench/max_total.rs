// Bench for LeetCode #3645: the star arm on
// 20 queries, each at the constraint ceiling
// of n = 100000, generated in the loop from
// the LCG seeded 3645 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continuing across queries.
// Each element draws a value uniform in
// 1..100000 and then a limit uniform in
// 1..100, inside the constraint range, so
// each of the 100 limit groups holds about
// 1000 values and sorting every bucket
// descending to take its top L does real
// work on every query. Generation is inside
// the timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and prints
// "20 cases: checksum N".
//

fn max_total(value: &[i64], limit: &[i64])
    -> i64
{
    let mut max_limit: i64 = 0;
    for i in 0..value.len() {
        if limit[i] > max_limit {
            max_limit = limit[i];
        }
    }
    let mut buckets: Vec<Vec<i64>> =
        vec![Vec::new(); (max_limit + 1) as usize];
    for i in 0..value.len() {
        if limit[i] >= 1 {
            buckets[limit[i] as usize]
                .push(value[i]);
        }
    }
    let mut ans: i64 = 0;
    for l in 1..max_limit + 1 {
        let bucket = &mut buckets[l as usize];
        bucket.sort();
        bucket.reverse();
        let take =
            std::cmp::min(l, bucket.len() as i64);
        for i in 0..take {
            ans += bucket[i as usize];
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
    let mut state: i64 = 3645;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut value: Vec<i64> =
            Vec::with_capacity(100000);
        let mut limit: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            value.push(
                1 + next_random(&mut state)
                    % 100000);
            limit.push(
                1 + next_random(&mut state) % 100);
        }
        let got = max_total(&value, &limit);
        check = (check * 131 + got)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
