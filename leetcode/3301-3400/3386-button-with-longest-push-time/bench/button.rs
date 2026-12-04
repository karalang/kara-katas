// LeetCode #3386 bench -- mirrors button.kara: one walk over the events,
// each press's time the gap since the press before, the longest kept with
// its button, a tie going to the smaller index.

fn button_with_longest_time(events: &[Vec<i64>]) -> i64 {
    let mut best_index = events[0][0];
    let mut best_time = events[0][1];
    for i in 1..events.len() {
        let (index, took) = (events[i][0], events[i][1] - events[i - 1][1]);
        if took > best_time || (took == best_time && index < best_index) {
            best_index = index;
            best_time = took;
        }
    }
    best_index
}

// ---- the bench --------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 1000 events, the constraints' most, buttons up to 10^5 and gaps of 1
    // to 100, drawn once; then 60000 rounds, the r-th giving one press a
    // new button and a new time between its neighbours, and answering
    let mut seed = 3386;
    let n: i64 = 1000;
    let mut events: Vec<Vec<i64>> = Vec::new();
    let mut time = 0;
    for _ in 0..n {
        time += 1 + next_random(&mut seed) % 100;
        events.push(vec![1 + next_random(&mut seed) % 100000, time]);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..60000i64 {
        let i = (1 + r * 7919 % (n - 2)) as usize;
        events[i][0] = 1 + next_random(&mut seed) % 100000;
        let (low, high) = (events[i - 1][1], events[i + 1][1]);
        if high - low > 1 {
            events[i][1] = low + 1 + next_random(&mut seed) % (high - low - 1);
        }
        let got = button_with_longest_time(&events);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("60000 rounds over 1000 events: sum {}, checksum {}", total, check);
}
