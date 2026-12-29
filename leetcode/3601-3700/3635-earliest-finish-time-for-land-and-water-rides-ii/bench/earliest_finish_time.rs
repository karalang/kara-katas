// Bench for LeetCode #3635: the star
// arm on 50 queries, each at the
// constraint ceiling of n = m = 50000
// rides, generated in the loop from the
// LCG seeded 3635 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws the
// 50000 land starts, 50000 land
// durations, 50000 water starts and
// 50000 water durations in that order,
// each value 1 + draw % 100000, so
// starts and durations spread over
// the whole 1..100000 constraint
// range.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + got) % 1000000007 and prints
// "50 cases: checksum N".
//

fn earliest_after(
    first_start: &[i64],
    first_duration: &[i64],
    second_start: &[i64],
    second_duration: &[i64],
) -> i64 {
    let mut first_end =
        first_start[0] + first_duration[0];
    for i in 1..first_start.len() {
        let end =
            first_start[i] + first_duration[i];
        if end < first_end {
            first_end = end;
        }
    }
    let mut best: i64 = 0;
    let mut seen = false;
    for j in 0..second_start.len() {
        let mut start = second_start[j];
        if first_end > start {
            start = first_end;
        }
        let cand = start + second_duration[j];
        if !seen || cand < best {
            best = cand;
            seen = true;
        }
    }
    best
}

fn earliest_finish_time(
    land_start: &[i64],
    land_duration: &[i64],
    water_start: &[i64],
    water_duration: &[i64],
) -> i64 {
    if land_start.is_empty()
        || water_start.is_empty()
    {
        return 0;
    }
    let land_first = earliest_after(
        land_start,
        land_duration,
        water_start,
        water_duration,
    );
    let water_first = earliest_after(
        water_start,
        water_duration,
        land_start,
        land_duration,
    );
    if land_first < water_first {
        land_first
    } else {
        water_first
    }
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3635;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut land_start =
            Vec::with_capacity(50000);
        for _i in 0..50000 {
            land_start.push(
                1 + next_random(&mut state) % 100000);
        }
        let mut land_duration =
            Vec::with_capacity(50000);
        for _i in 0..50000 {
            land_duration.push(
                1 + next_random(&mut state) % 100000);
        }
        let mut water_start =
            Vec::with_capacity(50000);
        for _i in 0..50000 {
            water_start.push(
                1 + next_random(&mut state) % 100000);
        }
        let mut water_duration =
            Vec::with_capacity(50000);
        for _i in 0..50000 {
            water_duration.push(
                1 + next_random(&mut state) % 100000);
        }
        check = (check * 131
            + earliest_finish_time(
                &land_start,
                &land_duration,
                &water_start,
                &water_duration,
            ))
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
