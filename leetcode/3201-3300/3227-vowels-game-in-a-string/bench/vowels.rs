// LeetCode #3227 -- Alice wins exactly when there is a vowel. With none
// she cannot move. With an odd count she takes the whole string; with an
// even count she takes all but the last vowel, and whatever Bob then
// takes leaves a vowel for her to take with everything else. O(n)

fn does_alice_win(s: &String) -> bool {
    s.chars().any(|c| "aeiou".contains(c))
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let consonants = ['b', 'c', 'd', 'f', 'g', 'h', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't', 'x', 'y', 'z'];
    let vowels = ['a', 'e', 'i', 'o', 'u'];
    let mut seed = 3227;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..20 {
        let at = if next_random(&mut seed) % 2 == 0 {
            let a = next_random(&mut seed);
            (a * 32768 + next_random(&mut seed)) % 100000
        } else {
            -1
        };
        let mut s = String::new();
        for i in 0..100000 {
            if i == at {
                s.push(vowels[(next_random(&mut seed) % 5) as usize]);
            } else {
                s.push(consonants[(next_random(&mut seed) % 17) as usize]);
            }
        }
        strings.push(s);
    }
    let mut wins = 0;
    let mut check: i64 = 0;
    for _ in 0..100 {
        for (i, s) in strings.iter().enumerate() {
            let won = does_alice_win(s);
            if won {
                wins += 1;
            }
            check = (check * 31 + if won { i as i64 + 1 } else { 0 }) % 1000000007;
        }
    }
    println!("20 strings of 100000 letters, 100 rounds: Alice wins {wins}, checksum {check}");
}
