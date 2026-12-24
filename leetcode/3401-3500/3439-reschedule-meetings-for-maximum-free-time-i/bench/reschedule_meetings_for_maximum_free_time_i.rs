// LeetCode #3439 bench -- Rust: the star arm
// (gaps plus a sliding window) on 200 queries from
// the LCG, each with 20000 meetings: one draw per
// meeting gives a gap of r mod 6 and a duration of
// 1 + (r / 6) mod 5, then a trailing gap and k in
// 1..n. The checksum folds in each answer.
// Generation is inside the timed region.

fn reschedule_meetings_for_maximum_free_time_i(
    event_time: i64,
    k: i64,
    start_time: &[i64],
    end_time: &[i64],
) -> i64 {
    let mut gaps: Vec<i64> = Vec::with_capacity(start_time.len() + 1);
    let mut prev_end = 0;
    for i in 0..start_time.len() {
        gaps.push(start_time[i] - prev_end);
        prev_end = end_time[i];
    }
    gaps.push(event_time - prev_end);
    let width = (k.max(0).min(start_time.len() as i64) + 1) as usize;
    let mut window: i64 = gaps[..width].iter().sum();
    let mut best = window;
    for i in width..gaps.len() {
        window += gaps[i] - gaps[i - width];
        if window > best {
            best = window;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3439;
    let mut check: i64 = 0;
    for _q in 0..200 {
        let mut start_time: Vec<i64> = Vec::with_capacity(20000);
        let mut end_time: Vec<i64> = Vec::with_capacity(20000);
        let mut at = 0;
        for _i in 0..20000 {
            let r = next_random(&mut seed);
            at += r % 6;
            start_time.push(at);
            at += 1 + (r / 6) % 5;
            end_time.push(at);
        }
        let event_time = at + next_random(&mut seed) % 6;
        let k = 1 + next_random(&mut seed) % 20000;
        let got =
            reschedule_meetings_for_maximum_free_time_i(event_time, k, &start_time, &end_time);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
