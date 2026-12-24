// LeetCode #3484 bench -- Rust: the star arm (sparse
// HashMap<String, i64> keyed by cell name) on one
// sheet of 1000 rows driven through 500000 calls
// generated from the LCG, three draws per call: the
// kind is set 5/10, reset 2/10, get 3/10; the cell is
// a uniform column and a row in 1..1000; a set stores
// (ra * 3 + rb) % 100001; a get builds a formula
// naming that cell plus, alternating by the kind
// draw, a constant (ra + rb) % 100001 or the
// transposed cell. Every get_value result folds into
// the checksum by (check * 131 + got) % 1000000007.
// Cell names and formula strings are built inside
// the timed region for every implementation, and
// every implementation parses them back.

use std::collections::HashMap;

struct Spreadsheet {
    cells: HashMap<String, i64>,
    // kept for API parity; the sparse map never reads it
    #[allow(dead_code)]
    rows: i64,
}

impl Spreadsheet {
    fn new(rows: i64) -> Spreadsheet {
        Spreadsheet {
            cells: HashMap::new(),
            rows,
        }
    }

    fn set_cell(&mut self, cell: String, value: i64) {
        self.cells.insert(cell, value);
    }

    fn reset_cell(&mut self, cell: String) {
        self.cells.remove(&cell);
    }

    fn operand(&self, part: &str) -> i64 {
        let b = part.as_bytes();
        if (b'A'..=b'Z').contains(&b[0]) {
            self.cells.get(part).copied().unwrap_or(0)
        } else {
            part.parse().unwrap()
        }
    }

    fn get_value(&self, formula: String) -> i64 {
        let mut total: i64 = 0;
        for part in formula[1..].split('+') {
            total += self.operand(part);
        }
        total
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn cell_name(col: i64, row: i64) -> String {
    format!("{}{}", (b'A' + col as u8) as char, row)
}

fn main() {
    let mut seed: i64 = 3484;
    let mut check: i64 = 0;
    let mut sheet = Spreadsheet::new(1000);
    for _ in 0..500000 {
        let rk = next_random(&mut seed);
        let ra = next_random(&mut seed);
        let rb = next_random(&mut seed);
        let cell = cell_name(ra % 26, 1 + rb % 1000);
        if rk % 10 < 5 {
            sheet.set_cell(cell, (ra * 3 + rb) % 100001);
        } else if rk % 10 < 7 {
            sheet.reset_cell(cell);
        } else {
            let formula = if rk % 2 == 0 {
                format!("={}+{}", cell, (ra + rb) % 100001)
            } else {
                format!(
                    "={}+{}",
                    cell,
                    cell_name(rb % 26, 1 + ra % 1000)
                )
            };
            check = fold(check, sheet.get_value(formula));
        }
    }
    println!("500000 ops: checksum {}", check);
}
