// LeetCode #3017: Count the Number of Houses at a Certain Distance II --
// the bench twin of houses.kara: the street as a cycle of the houses x to
// y with a tail off each end, and from each house a few runs of
// distances added at once to a difference array.
fn add(diff: &mut [i64], lo: i64, hi: i64, times: i64) {
    if lo <= hi {
        diff[lo as usize] += times;
        diff[(hi + 1) as usize] -= times;
    }
}

fn cycle_from(diff: &mut [i64], p: i64, l: i64) {
    // the l houses of the cycle, seen from p streets before one of them
    if p > 0 {
        add(diff, p, p, 1);
    }
    add(diff, p + 1, p + (l - 1) / 2, 2);
    if l % 2 == 0 {
        add(diff, p + l / 2, p + l / 2, 1);
    }
}

fn count_of_pairs(n: i64, x: i64, y: i64) -> Vec<i64> {
    let (x, y) = (x.min(y), x.max(y));
    let l = y - x + 1;
    let (a, b) = (x - 1, n - y);
    let chord = (y - x).min(1);
    let mut diff = vec![0i64; (n + 2) as usize];
    for i in 1..n + 1 {
        if i < x {
            let p = x - i;
            add(&mut diff, 1, i - 1, 1);
            add(&mut diff, 1, p - 1, 1);
            cycle_from(&mut diff, p, l);
            add(&mut diff, p + chord + 1, p + chord + b, 1);
        } else if i > y {
            let p = i - y;
            add(&mut diff, 1, n - i, 1);
            add(&mut diff, 1, p - 1, 1);
            cycle_from(&mut diff, p, l);
            add(&mut diff, p + chord + 1, p + chord + a, 1);
        } else {
            cycle_from(&mut diff, 0, l);
            let to_x = (i - x).min(l - (i - x));
            let to_y = (y - i).min(l - (y - i));
            add(&mut diff, to_x + 1, to_x + a, 1);
            add(&mut diff, to_y + 1, to_y + b, 1);
        }
    }
    let mut result = vec![0i64; n as usize];
    let mut run = 0;
    for k in 1..n + 1 {
        run += diff[k as usize];
        result[(k - 1) as usize] = run;
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20, 100000i64, 3i64);
    let mut seed = 3017;
    let mut streets: Vec<(i64, i64)> = Vec::new();
    for _ in 0..count {
        let x = 1 + next_random(&mut seed) % n;
        let y = 1 + next_random(&mut seed) % n;
        streets.push((x, y));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for &(x, y) in streets.iter() {
            for c in count_of_pairs(n, x, y).iter() {
                check = (check * 31 + c + round) % 1000000007;
            }
        }
    }
    println!("{} streets of {} houses, {} rounds: checksum {}", count, n, rounds, check);
}
