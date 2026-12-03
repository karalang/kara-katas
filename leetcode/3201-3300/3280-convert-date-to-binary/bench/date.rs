// LeetCode #3280 -- the bench, in Rust, the same as date.kara: split the
// date at its dashes, parse each part, write each in binary with the `b`
// format spec, and join them with dashes again.

fn convert_date_to_binary(date: &str) -> String {
    let parts: Vec<String> = date.split('-').map(|part| format!("{:b}", part.parse::<i64>().unwrap())).collect();
    parts.join("-")
}

fn days_in(year: i64, month: i64) -> i64 {
    if month == 2 {
        if year % 4 == 0 && (year % 100 != 0 || year % 400 == 0) {
            29
        } else {
            28
        }
    } else if month == 4 || month == 6 || month == 9 || month == 11 {
        30
    } else {
        31
    }
}

fn main() {
    // every valid date from 1900-01-01 to 2100-12-31, the constraints'
    // range, written out before any is converted, then converted 40
    // times over
    let mut dates: Vec<String> = Vec::new();
    for year in 1900..2101 {
        for month in 1..13 {
            for day in 1..days_in(year, month) + 1 {
                dates.push(format!("{}-{:02}-{:02}", year, month, day));
            }
        }
    }
    let mut length = 0i64;
    let mut check = 0i64;
    for _ in 0..40 {
        for date in &dates {
            let answer = convert_date_to_binary(date);
            length += answer.len() as i64;
            check = (check * 131 + *answer.as_bytes().last().unwrap() as i64 + answer.len() as i64) % 1000000007;
        }
    }
    println!("{} dates, 40 rounds: answer length {}, checksum {}", dates.len(), length, check);
}
