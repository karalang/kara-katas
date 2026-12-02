// LeetCode #1904: The Number of Full Rounds You Have Played --
// the bench in Rust: the ★ arm over 20000000 calls, as number_of_rounds.kara.

fn minutes(t: &str) -> i64 {
    let (h, m) = t.split_once(':').unwrap();
    h.parse::<i64>().unwrap() * 60 + m.parse::<i64>().unwrap()
}

fn number_of_rounds(login_time: &str, logout_time: &str) -> i64 {
    let start = minutes(login_time);
    let mut end = minutes(logout_time);
    if end < start {
        end += 24 * 60;
    }
    (end / 15 - (start + 14) / 15).max(0)
}

fn main() {
    let times: Vec<String> = (0..1440).map(|m| format!("{:02}:{:02}", m / 60, m % 60)).collect();
    let mut check: i64 = 0;
    for i in 0..20000000i64 {
        let a = (check + i) % 1440;
        let b = (a + 1 + (check / 7 + i * 13) % 1439) % 1440;
        check = (check * 31 + number_of_rounds(&times[a as usize], &times[b as usize])) % 1000000007;
    }
    println!("20000000 calls: checksum {}", check);
}
