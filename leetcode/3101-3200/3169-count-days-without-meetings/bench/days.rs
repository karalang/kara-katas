// Mirror of days.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn value(top: i64, seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    1 + (hi * 32768 + lo) % top
}

fn count_days(days: i64, meetings: &[(i64, i64)]) -> i64 {
    let mut sorted = meetings.to_vec();
    sorted.sort();
    let mut free = 0;
    let mut covered = 0;
    for &(start, end) in sorted.iter() {
        if start > covered + 1 {
            free += start - covered - 1;
        }
        covered = covered.max(end);
    }
    free + days - covered
}

fn main() {
    let mut seed: i64 = 3169;
    let longest = [1000, 10000, 100000, 1000000];
    let mut cases: Vec<Vec<(i64, i64)>> = Vec::new();
    for c in 0..16 {
        let meetings: Vec<(i64, i64)> = (0..100000)
            .map(|_| {
                let start = value(1000000000, &mut seed);
                let end = (start + value(longest[c % 4], &mut seed) - 1).min(1000000000);
                (start, end)
            })
            .collect();
        cases.push(meetings);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..2 {
        for meetings in cases.iter() {
            let free = count_days(1000000000, meetings);
            total += free;
            check = (check * 31 + free) % 1000000007;
        }
    }
    println!("16 cases of 100000 meetings, 2 rounds: {} free days, checksum {}", total, check);
}
