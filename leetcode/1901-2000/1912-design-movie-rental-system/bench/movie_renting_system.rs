// LeetCode #1912: Design Movie Rental System --
// the bench in Rust: the ★ arm over 12 rounds, as movie_renting_system.kara.
use std::collections::{BTreeSet, HashMap};

struct MovieRentingSystem {
    unrented: HashMap<i64, BTreeSet<(i64, i64)>>,
    rented: BTreeSet<(i64, i64, i64)>,
    price: HashMap<(i64, i64), i64>,
}

impl MovieRentingSystem {
    fn new(_n: i64, entries: &[Vec<i64>]) -> Self {
        let mut unrented: HashMap<i64, BTreeSet<(i64, i64)>> = HashMap::new();
        let mut price = HashMap::new();
        for e in entries.iter() {
            let (shop, movie, p) = (e[0], e[1], e[2]);
            unrented.entry(movie).or_default().insert((p, shop));
            price.insert((shop, movie), p);
        }
        MovieRentingSystem { unrented, rented: BTreeSet::new(), price }
    }

    fn search(&self, movie: i64) -> Vec<i64> {
        match self.unrented.get(&movie) {
            Some(copies) => copies.iter().take(5).map(|c| c.1).collect(),
            None => Vec::new(),
        }
    }

    fn rent(&mut self, shop: i64, movie: i64) {
        let p = self.price[&(shop, movie)];
        self.unrented.get_mut(&movie).unwrap().remove(&(p, shop));
        self.rented.insert((p, shop, movie));
    }

    fn drop(&mut self, shop: i64, movie: i64) {
        let p = self.price[&(shop, movie)];
        self.rented.remove(&(p, shop, movie));
        self.unrented.get_mut(&movie).unwrap().insert((p, shop));
    }

    fn report(&self) -> Vec<Vec<i64>> {
        self.rented.iter().take(5).map(|r| vec![r.1, r.2]).collect()
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn drawn_entries(seed: &mut i64, n: i64, movies: i64, count: usize, most_price: i64) -> Vec<Vec<i64>> {
    let mut held = std::collections::HashSet::new();
    let mut entries = Vec::new();
    while entries.len() < count {
        let shop = next_random(seed) % n;
        let movie = 1 + next_random(seed) % movies;
        if held.insert((shop, movie)) {
            entries.push(vec![shop, movie, 1 + next_random(seed) % most_price]);
        }
    }
    entries
}

fn drawn_ops(seed: &mut i64, entries: &[Vec<i64>], movies: i64, calls: usize) -> Vec<Vec<i64>> {
    let mut out_now = vec![false; entries.len()];
    let mut ops = Vec::new();
    for _ in 0..calls {
        let kind = next_random(seed) % 5;
        if kind < 2 {
            ops.push(vec![0, 1 + next_random(seed) % (movies + 1)]);
        } else if kind == 2 {
            ops.push(vec![3]);
        } else {
            let k = (next_random(seed) % entries.len() as i64) as usize;
            let op = if out_now[k] { 2 } else { 1 };
            out_now[k] = !out_now[k];
            ops.push(vec![op, entries[k][0], entries[k][1]]);
        }
    }
    ops
}

fn fold(check: i64, answer: &[i64]) -> i64 {
    let mut c = (check * 31 + answer.len() as i64) % 1000000007;
    for x in answer {
        c = (c * 31 + x + 1) % 1000000007;
    }
    c
}

fn main() {
    let mut seed = 1912;
    let mut work = Vec::new();
    for _ in 0..4 {
        let entries = drawn_entries(&mut seed, 300000, 100, 100000, 10000);
        let ops = drawn_ops(&mut seed, &entries, 100, 100000);
        work.push((entries, ops));
    }
    let mut check: i64 = 0;
    for i in 0..12i64 {
        let (entries, ops) = &work[((check + i) % 4) as usize];
        let mut sys = MovieRentingSystem::new(300000, entries);
        for op in ops.iter() {
            if op[0] == 0 {
                check = fold(check, &sys.search(op[1]));
            } else if op[0] == 1 {
                sys.rent(op[1], op[2]);
            } else if op[0] == 2 {
                sys.drop(op[1], op[2]);
            } else {
                for pair in sys.report().iter() {
                    check = fold(check, pair);
                }
            }
        }
    }
    println!("12 rounds: checksum {}", check);
}
