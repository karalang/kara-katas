// Bench for LeetCode #3594: the star arm on
// 50 cases of n = 9, k = 5, m = 5 (k and m
// at their ceilings; n = 12 makes the
// Python mirror take seconds per case, so
// the bench stops at 9), generated in the
// loop: for case c, time[i] = 1 + (c * 31 +
// i * 17) % 100 and mul[j] = (50 + (c * 37 +
// j * 53) % 151) / 100, hundredths in
// 0.50..2.00. Generation is inside the
// timed region for every implementation.
// The sink folds every answer quantized to
// thousandths -- q = -1000 for -1, else
// floor(answer * 1000 + 0.5) -- as check =
// (check * 131 + q + 1000) % 1000000007,
// and prints "50 cases: checksum N".
// Quantizing keeps the sink identical
// across implementations even if optimal
// schedules sum legs in different orders:
// every leg is a multiple of 0.01.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_time(n: i64, k: i64, m: i64,
            time: &[i64], mul: &[f64]) -> f64 {
    if n == 0 {
        return 0.0;
    }
    let masks = 1usize << n;
    let full = masks - 1;
    let mut slowest = vec![0i64; masks];
    for mask in 1..masks {
        let mut i = 0;
        while mask & (1 << i) == 0 {
            i += 1;
        }
        slowest[mask] = slowest[mask ^ (1 << i)]
            .max(time[i]);
    }
    let mut dist = vec![1e18f64;
        masks * m as usize * 2];
    // Distances are non-negative, so their
    // bit patterns order like the values;
    // Reverse makes the max-heap pop the
    // smallest (distance, state) pair.
    let mut heap: BinaryHeap<
        Reverse<(u64, i64)>> = BinaryHeap::new();
    dist[0] = 0.0;
    heap.push(Reverse((0.0f64.to_bits(), 0)));
    while let Some(Reverse((bits, state))) =
            heap.pop() {
        let d = f64::from_bits(bits);
        if d > dist[state as usize] {
            continue;
        }
        let side = state % 2;
        let stage = (state / 2) % m;
        let mask = (state / (2 * m)) as usize;
        if mask == full {
            return d;
        }
        if side == 0 {
            let remaining = full ^ mask;
            let mut group = remaining;
            while group > 0 {
                if (group.count_ones() as i64)
                        <= k {
                    let leg = slowest[group]
                        as f64
                        * mul[stage as usize];
                    let next_stage = (stage
                        + leg.floor() as i64)
                        % m;
                    let next = (((mask | group)
                        as i64 * m + next_stage)
                        * 2 + 1) as usize;
                    if d + leg < dist[next] {
                        dist[next] = d + leg;
                        heap.push(Reverse((
                            (d + leg).to_bits(),
                            next as i64)));
                    }
                }
                group = (group - 1) & remaining;
            }
        } else {
            for i in 0..n {
                if mask & (1usize << i) != 0 {
                    let leg = time[i as usize]
                        as f64
                        * mul[stage as usize];
                    let next_stage = (stage
                        + leg.floor() as i64)
                        % m;
                    let next = (((mask
                        ^ (1usize << i)) as i64
                        * m + next_stage) * 2)
                        as usize;
                    if d + leg < dist[next] {
                        dist[next] = d + leg;
                        heap.push(Reverse((
                            (d + leg).to_bits(),
                            next as i64)));
                    }
                }
            }
        }
    }
    -1.0
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..50i64 {
        let mut time: Vec<i64> = Vec::new();
        for i in 0..9i64 {
            time.push(1 + (c * 31 + i * 17)
                % 100);
        }
        let mut mul: Vec<f64> = Vec::new();
        for j in 0..5i64 {
            mul.push((50 + (c * 37 + j * 53)
                % 151) as f64 / 100.0);
        }
        let answer = min_time(9, 5, 5, &time,
            &mul);
        let q = if answer < 0.0 {
            -1000
        } else {
            (answer * 1000.0 + 0.5).floor()
                as i64
        };
        check = (check * 131 + q + 1000)
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
