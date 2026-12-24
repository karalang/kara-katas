// LeetCode #3391 bench -- Rust: the star arm (flat
// Vec<bool> cells, per-layer counts, layers ranked in
// a BTreeSet<(count, x)> -- Rust's spelling of Kara's
// SortedSet -- so largest_matrix reads the last pair)
// on 150 random cases from the LCG: n = 32, 20000
// set/unset calls each, largest_matrix folded into the
// checksum after every 64 calls and at the end.
// Generation is inside the timed region.
use std::collections::BTreeSet;

struct Matrix3D {
    n: i64,
    cells: Vec<bool>,
    counts: Vec<i64>,
    ranked: BTreeSet<(i64, i64)>,
}

impl Matrix3D {
    fn new(n: i64) -> Matrix3D {
        Matrix3D {
            n,
            cells: vec![false; (n * n * n) as usize],
            counts: vec![0; n as usize],
            ranked: (0..n).map(|x| (0, x)).collect(),
        }
    }

    fn set_cell(&mut self, x: i64, y: i64, z: i64) {
        let at = ((x * self.n + y) * self.n + z) as usize;
        if !self.cells[at] {
            self.cells[at] = true;
            self.ranked.remove(&(self.counts[x as usize], x));
            self.counts[x as usize] += 1;
            self.ranked.insert((self.counts[x as usize], x));
        }
    }

    fn unset_cell(&mut self, x: i64, y: i64, z: i64) {
        let at = ((x * self.n + y) * self.n + z) as usize;
        if self.cells[at] {
            self.cells[at] = false;
            self.ranked.remove(&(self.counts[x as usize], x));
            self.counts[x as usize] -= 1;
            self.ranked.insert((self.counts[x as usize], x));
        }
    }

    fn largest_matrix(&self) -> i64 {
        self.ranked.iter().last().unwrap().1
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, value: i64) -> i64 {
    (check * 131 + value + 1) % 1000000007
}

fn main() {
    let mut seed: i64 = 3391;
    let mut check: i64 = 0;
    for _case in 0..150 {
        let mut matrix = Matrix3D::new(32);
        for op in 0..20000 {
            let r1 = next_random(&mut seed);
            let r2 = next_random(&mut seed);
            let x = (r1 / 2) % 32;
            let y = r2 % 32;
            let z = (r2 / 32) % 32;
            if r1 % 2 == 0 {
                matrix.set_cell(x, y, z);
            } else {
                matrix.unset_cell(x, y, z);
            }
            if op % 64 == 63 {
                check = fold(check, matrix.largest_matrix());
            }
        }
        check = fold(check, matrix.largest_matrix());
    }
    println!("150 random cases: checksum {}", check);
}
