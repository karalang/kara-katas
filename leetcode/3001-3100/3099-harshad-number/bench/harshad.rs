// LeetCode #3099 bench -- the ★ arm's mirror: the digits peeled off with
// % 10 and / 10 and summed, then x tested against the sum.

fn sum_of_the_digits_of_harshad_number(x: i64) -> i64 {
    let mut digits = 0;
    let mut rest = x;
    while rest > 0 {
        digits += rest % 10;
        rest /= 10;
    }
    if x % digits == 0 { digits } else { -1 }
}

fn main() {
    let limit: i64 = 8000000;
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for x in 1..limit + 1 {
        let answer = sum_of_the_digits_of_harshad_number(x);
        total += answer;
        check = (check * 31 + answer + 1) % 1000000007;
    }
    println!("1 to {}: answer sum {}, checksum {}", limit, total, check);
}
