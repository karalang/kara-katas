// Mirror of strings.kara (the ★ arm) and its bench.

fn extend(n: usize, prefix: &mut String, found: &mut Vec<String>) {
    if prefix.len() == n {
        found.push(prefix.clone());
        return;
    }
    if !prefix.ends_with('0') {
        prefix.push('0');
        extend(n, prefix, found);
        prefix.pop();
    }
    prefix.push('1');
    extend(n, prefix, found);
    prefix.pop();
}

fn valid_strings(n: usize) -> Vec<String> {
    let mut found: Vec<String> = Vec::new();
    let mut prefix = String::new();
    extend(n, &mut prefix, &mut found);
    found
}

fn main() {
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..1200 {
        let strings = valid_strings(18);
        let at = r % 18;
        let mut letters: i64 = 0;
        for s in strings.iter() {
            letters += s.as_bytes()[at] as i64;
        }
        total += strings.len() as i64;
        check = (check * 31 + letters) % 1000000007;
    }
    println!("n = 18, 1200 rounds: string sum {}, checksum {}", total, check);
}
