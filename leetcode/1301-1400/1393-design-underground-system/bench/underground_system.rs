// LeetCode #1393 bench -- Rust: the star arm: open trips in a
// `HashMap` by id, completed route totals in a `HashMap` by
// (from, to) pair. O(1) per op.
use std::collections::HashMap;
struct Sys { open: HashMap<i64, (i64, i64)>, routes: HashMap<(i64, i64), (i64, i64)> }
impl Sys {
    fn new() -> Self { Sys { open: HashMap::new(), routes: HashMap::new() } }
    fn check_in(&mut self, id: i64, station: i64, t: i64) { self.open.insert(id, (station, t)); }
    fn check_out(&mut self, id: i64, station: i64, t: i64) {
        let (from, start) = self.open.remove(&id).unwrap();
        let e = self.routes.entry((from, station)).or_insert((0, 0));
        e.0 += t - start; e.1 += 1;
    }
    fn avg(&self, from: i64, to: i64) -> f64 {
        let (total, count) = self.routes[&(from, to)];
        total as f64 / count as f64
    }
}

fn main() {
    let mut seed: i64 = 1393;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut sys = Sys::new();
        let mut t: i64 = 0;
        for i in 0..100000 {
            let id = i % 10000;
            seed = (seed * 1103515245 + 12345) % 2147483648; let from = (seed / 65536) % 100 + 1;
            seed = (seed * 1103515245 + 12345) % 2147483648; let to = (seed / 65536) % 100 + 1;
            seed = (seed * 1103515245 + 12345) % 2147483648; t += (seed / 65536) % 5 + 1;
            sys.check_in(id, from, t);
            seed = (seed * 1103515245 + 12345) % 2147483648; t += (seed / 65536) % 20 + 1;
            sys.check_out(id, to, t);
            if i % 100 == 99 { check = (check * 131 + (sys.avg(from, to) * 1000.0 + 0.5) as i64) % 1000000007; }
        }
    }
    println!("1393 bench checksum {}", check);
}
