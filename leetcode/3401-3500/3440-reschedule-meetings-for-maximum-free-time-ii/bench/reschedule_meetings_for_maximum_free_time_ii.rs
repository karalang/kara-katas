// LeetCode #3440 bench -- Rust: the star arm (gaps
// plus the three largest gaps) on 200 random
// schedules from the LCG: 8000..12000 meetings, a
// gap of 0..9 before each, durations 1..10, and a
// trailing gap of 0..9. The checksum folds in each
// case's answer. Generation is inside the timed
// region.

fn reschedule_meetings(event_time: i64, start_time: &[i64], end_time: &[i64]) -> i64 {
    let n = start_time.len();
    if n == 0 {
        return event_time;
    }
    let mut gaps: Vec<i64> = Vec::new();
    gaps.push(start_time[0]);
    for i in 1..n {
        gaps.push(start_time[i] - end_time[i - 1]);
    }
    gaps.push(event_time - end_time[n - 1]);
    let mut top: Vec<(i64, i64)> = Vec::new();
    for (i, g) in gaps.iter().enumerate() {
        top.push((*g, i as i64));
        top.sort();
        if top.len() > 3 {
            top.remove(0);
        }
    }
    let mut best = top[top.len() - 1].0;
    for i in 0..n {
        let duration = end_time[i] - start_time[i];
        let merged = gaps[i] + duration + gaps[i + 1];
        let mut fits_elsewhere = false;
        for (size, index) in top.iter() {
            if *index != i as i64 && *index != i as i64 + 1 && *size >= duration {
                fits_elsewhere = true;
            }
        }
        let candidate = if fits_elsewhere { merged } else { merged - duration };
        if candidate > best {
            best = candidate;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3440;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let n = 8000 + next_random(&mut seed) % 4001;
        let mut starts: Vec<i64> = Vec::new();
        let mut ends: Vec<i64> = Vec::new();
        let mut at: i64 = 0;
        for _i in 0..n {
            let start = at + next_random(&mut seed) % 10;
            let end = start + 1 + next_random(&mut seed) % 10;
            starts.push(start);
            ends.push(end);
            at = end;
        }
        let event = at + next_random(&mut seed) % 10;
        check = (check * 131 + reschedule_meetings(event, &starts, &ends)) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
