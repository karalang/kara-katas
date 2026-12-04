// LeetCode #1773: Count Items Matching a Rule -- the bench in Rust,
// mirroring count_matches.kara: the rule's key picking a field's place and
// the matching items counted.
fn count_matches(items: &[Vec<String>], rule_key: &str, rule_value: &str) -> i32 {
    let field = match rule_key {
        "type" => 0,
        "color" => 1,
        _ => 2,
    };
    items.iter().filter(|item| item[field] == rule_value).count() as i32
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(seed: &mut i64) -> String {
    let n = 1 + next_random(seed) % 3;
    (0..n).map(|_| (97 + next_random(seed) % 3) as u8 as char).collect()
}

fn main() {
    let mut seed: i64 = 1773;
    let mut items: Vec<Vec<String>> = Vec::new();
    for _ in 0..10000 {
        let kind = random_word(&mut seed);
        let color = random_word(&mut seed);
        let name = random_word(&mut seed);
        items.push(vec![kind, color, name]);
    }
    let keys = ["type", "color", "name"];
    let mut check: i64 = 0;
    for call in 0..6000i64 {
        let field = ((check + call) % 3) as usize;
        let value = items[((check + call * 7919) % 10000) as usize][field].clone();
        check = (check * 31 + count_matches(&items, keys[field], &value) as i64) % 1000000007;
    }
    println!("6000 calls over 10000 items: checksum {}", check);
}
