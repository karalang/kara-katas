// LeetCode #2975: Maximum Square Area by Removing Fences From a Field --
// the bench twin of squares.kara: every horizontal gap in a set, every
// vertical gap looked up in it, the largest found squared.
use std::collections::HashSet;

fn maximize_square_area(m: i64, n: i64, h_fences: &Vec<i64>, v_fences: &Vec<i64>) -> i64 {
    let mut hs = h_fences.clone();
    hs.push(1);
    hs.push(m);
    let mut vs = v_fences.clone();
    vs.push(1);
    vs.push(n);
    let mut gaps: HashSet<i64> = HashSet::new();
    for i in 0..hs.len() {
        for j in i + 1..hs.len() {
            gaps.insert((hs[i] - hs[j]).abs());
        }
    }
    let mut side = 0;
    for i in 0..vs.len() {
        for j in i + 1..vs.len() {
            let gap = (vs[i] - vs[j]).abs();
            if gap > side && gaps.contains(&gap) {
                side = gap;
            }
        }
    }
    if side == 0 {
        return -1;
    }
    side * side % 1000000007
}

static mut SEED: i64 = 2975;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn fences(k: i64, side: i64) -> Vec<i64> {
    let mut places: Vec<i64> = Vec::new();
    if side > 2 {
        for _ in 0..k {
            let wide = next_random() * 32768 + next_random();
            places.push(2 + wide % (side - 2));
        }
    }
    places.sort();
    places.dedup();
    for i in (1..places.len()).rev() {
        let j = (next_random() % (i as i64 + 1)) as usize;
        places.swap(i, j);
    }
    places
}

fn main() {
    let (count, rounds) = (50, 3i64);
    let (m, n) = (1000000000i64, 999999999i64);
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let h = fences(600, m);
        let v = fences(600, n);
        cases.push((h, v));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (h, v) in &cases {
            check = (check * 31 + maximize_square_area(m, n, h, v) + round) % 1000000007;
        }
    }
    println!("{} fields with 600 fences each way, {} rounds: checksum {}", count, rounds, check);
}
