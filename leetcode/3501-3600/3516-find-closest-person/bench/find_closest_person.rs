// LeetCode #3516 bench -- Rust: the star
// arm (compare |x - z| with |y - z|; the
// smaller wins, equality ties) on
// 2000000 random triples, each coordinate
// in 1..=100, from the LCG (seed 3516).
// The arm itself is O(1), so the workload
// is millions of triples and generation
// (three LCG draws per triple) is inside
// the timed region for every
// implementation. The checksum folds in
// each answer.

fn find_closest_person(x: i64, y: i64, z: i64) -> i64 {
    let d1 = (x - z).abs();
    let d2 = (y - z).abs();
    if d1 < d2 {
        1
    } else if d2 < d1 {
        2
    } else {
        0
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3516;
    let mut check: i64 = 0;
    for _case in 0..2000000 {
        let x = 1 + next_random(&mut seed) % 100;
        let y = 1 + next_random(&mut seed) % 100;
        let z = 1 + next_random(&mut seed) % 100;
        let got = find_closest_person(x, y, z);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("2000000 random cases: checksum {}", check);
}
