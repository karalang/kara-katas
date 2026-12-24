// LeetCode #2408 bench -- Rust: the star arm (HashMap from
// table name to its rows, empty tombstones for removals) on
// 200 cases of 400 operations from the LCG: eight tables a..h
// with 1..3 columns, each operation drawing kind, table (one
// past the last is the unknown "zz"), row width and one-letter
// cells, row id 0..15 and column id 0..4, in that order.

use std::collections::HashMap;

struct Sql {
    tables: HashMap<String, Vec<Vec<String>>>,
    columns: HashMap<String, i64>,
}

impl Sql {
    fn new(names: &[&str], columns: &[i64]) -> Sql {
        let mut sql = Sql {
            tables: HashMap::new(),
            columns: HashMap::new(),
        };
        for i in 0..names.len() {
            sql.tables.insert(names[i].to_string(), Vec::new());
            sql.columns.insert(names[i].to_string(), columns[i]);
        }
        sql
    }

    fn ins(&mut self, name: &str, row: Vec<String>) -> bool {
        match self.columns.get(name) {
            Some(&width) if row.len() as i64 == width => {}
            _ => return false,
        }
        self.tables.get_mut(name).unwrap().push(row);
        true
    }

    fn rmv(&mut self, name: &str, row_id: i64) {
        if let Some(rows) = self.tables.get_mut(name) {
            if row_id >= 1 && row_id as usize <= rows.len() {
                rows[row_id as usize - 1] = Vec::new();
            }
        }
    }

    fn sel(&self, name: &str, row_id: i64, column_id: i64) -> String {
        let rows = match self.tables.get(name) {
            Some(rows) => rows,
            None => return "<null>".to_string(),
        };
        if row_id < 1 || row_id as usize > rows.len() {
            return "<null>".to_string();
        }
        let row = &rows[row_id as usize - 1];
        if column_id < 1 || column_id as usize > row.len() {
            return "<null>".to_string();
        }
        row[column_id as usize - 1].clone()
    }

    fn exp(&self, name: &str) -> Vec<String> {
        let mut out = Vec::new();
        if let Some(rows) = self.tables.get(name) {
            for (i, row) in rows.iter().enumerate() {
                if !row.is_empty() {
                    out.push(format!("{},{}", i + 1, row.join(",")));
                }
            }
        }
        out
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn tally(answer: &str, check: i64) -> i64 {
    let mut check = check;
    for c in answer.chars() {
        check = (check * 131 + c as i64) % 1000000007;
    }
    (check * 131 + 1) % 1000000007
}

fn main() {
    let names = ["a", "b", "c", "d", "e", "f", "g", "h"];
    let columns = [1, 2, 3, 1, 2, 3, 1, 2];
    let mut seed: i64 = 2408;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut sql = Sql::new(&names, &columns);
        for _op in 0..400 {
            let kind = next_random(&mut seed) % 4;
            let table = next_random(&mut seed) % 9;
            let name = if table == 8 { "zz" } else { names[table as usize] };
            let width = 1 + next_random(&mut seed) % 4;
            let mut row: Vec<String> = Vec::new();
            for _ in 0..width {
                let ch = (97 + next_random(&mut seed) % 26) as u8 as char;
                row.push(ch.to_string());
            }
            let row_id = next_random(&mut seed) % 16;
            let column_id = next_random(&mut seed) % 5;
            let answer = if kind == 0 {
                sql.ins(name, row).to_string()
            } else if kind == 1 {
                sql.rmv(name, row_id);
                "null".to_string()
            } else if kind == 2 {
                sql.sel(name, row_id, column_id)
            } else {
                format!("[{}]", sql.exp(name).join(";"))
            };
            check = tally(&answer, check);
        }
    }
    println!("200 cases of 400 operations: checksum {}", check);
}
