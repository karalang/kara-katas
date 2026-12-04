// LeetCode #1396 bench -- Rust: each passenger's check-in kept in a
// HashMap by id, each route's total and count in a HashMap keyed by the
// pair of station names.
use std::collections::HashMap;

struct UndergroundSystem {
    inside: HashMap<i32, (String, i32)>,
    routes: HashMap<(String, String), (i64, i64)>,
}

impl UndergroundSystem {
    fn new() -> Self {
        UndergroundSystem { inside: HashMap::new(), routes: HashMap::new() }
    }

    fn check_in(&mut self, id: i32, station_name: String, t: i32) {
        self.inside.insert(id, (station_name, t));
    }

    fn check_out(&mut self, id: i32, station_name: &str, t: i32) {
        let (start, t0) = self.inside.remove(&id).unwrap();
        let route = (start, station_name.to_string());
        let (total, count) = self.routes.get(&route).cloned().unwrap_or((0, 0));
        self.routes.insert(route, (total + (t - t0) as i64, count + 1));
    }

    fn get_average_time(&self, start_station: &str, end_station: &str) -> f64 {
        let (total, count) = self.routes[&(start_station.to_string(), end_station.to_string())];
        total as f64 / count as f64
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let stations = ["Leyton", "Paradise", "Cambridge", "Waterloo", "Bank", "Angel", "Oval", "Temple"];
    let mut seed = 1396;
    let mut system = UndergroundSystem::new();
    let mut inside = vec![-1i64; 1000];
    let mut seen = vec![false; 64];
    let mut routes: Vec<i64> = Vec::new();
    let mut t: i64 = 0;
    let mut asked = 0;
    let mut check: i64 = 0;
    for _ in 0..3000000 {
        t += 1 + next_random(&mut seed) % 20;
        if next_random(&mut seed) % 3 == 2 && !routes.is_empty() {
            let r = routes[(next_random(&mut seed) % routes.len() as i64) as usize];
            let average = system.get_average_time(stations[(r / 8) as usize], stations[(r % 8) as usize]);
            check = (check * 131 + (average * 100000.0) as i64) % 1000000007;
            asked += 1;
            continue;
        }
        let rider = (next_random(&mut seed) % 1000) as usize;
        let s = next_random(&mut seed) % 8;
        if inside[rider] >= 0 {
            system.check_out(rider as i32, stations[s as usize], t as i32);
            let r = (inside[rider] * 8 + s) as usize;
            if !seen[r] {
                seen[r] = true;
                routes.push(r as i64);
            }
            inside[rider] = -1;
        } else {
            system.check_in(rider as i32, stations[s as usize].to_string(), t as i32);
            inside[rider] = s;
        }
    }
    println!("3 * 10^6 operations: {} averages, checksum {}", asked, check);
}
