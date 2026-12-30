// Bench for LeetCode #3664: the star arm on
// 2000 decks of 100 cards generated in the
// loop. The LCG seeded 3664 -- state = (state
// * 1103515245 + 12345) % 2147483648 --
// continues across decks; each deck draws x
// uniform over 'a'..'j', then 100 cards with
// both letters uniform over 'a'..'j', so
// about a fifth of the cards are relevant and
// the counting pass, the two ten-slot tables
// and the wildcard-split loop all do real
// work on every deck. Generation is inside
// the timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + answer) % 1000000007 and
// prints "2000 cases: checksum N".

fn group_pairs(counts: &[i64], extra: i64) -> i64 {
    let mut total = extra;
    let mut biggest = extra;
    for &c in counts {
        total += c;
        if c > biggest {
            biggest = c;
        }
    }
    let half = total / 2;
    let rest = total - biggest;
    if half < rest { half } else { rest }
}

fn score(cards: &[String], x: char) -> i64 {
    let mut left: Vec<i64> = vec![0; 10];
    let mut right: Vec<i64> = vec![0; 10];
    let mut both: i64 = 0;
    for card in cards {
        let mut chars = card.chars();
        let a = chars.next().unwrap();
        let b = chars.next().unwrap();
        if a == x && b == x {
            both += 1;
        } else if a == x {
            left[(b as i64 - 97) as usize] += 1;
        } else if b == x {
            right[(a as i64 - 97) as usize] += 1;
        }
    }
    let mut best: i64 = 0;
    for k in 0..both + 1 {
        let total = group_pairs(&left, k)
            + group_pairs(&right, both - k);
        if total > best {
            best = total;
        }
    }
    best
}

fn main() {
    let mut state: i64 = 3664;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        let x = (b'a' + (state % 10) as u8)
            as char;
        let mut cards: Vec<String> = Vec::new();
        for _i in 0..100 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            let a = state % 10;
            state = (state * 1103515245
                + 12345) % 2147483648;
            let b = state % 10;
            let mut s = String::new();
            s.push((b'a' + a as u8) as char);
            s.push((b'a' + b as u8) as char);
            cards.push(s);
        }
        let ans = score(&cards, x);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("2000 cases: checksum {}", check);
}
