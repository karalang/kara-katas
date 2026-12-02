// LeetCode #2696: Minimum String Length After Removing Substrings --
// benchmark. The ★ arm's stack of the letters kept. The same workload as
// lengths.kara, lengths.c, go-seq/main.go and lengths.py.

fn min_length(s: &str) -> i64 {
    let mut stack: Vec<char> = Vec::new();
    for c in s.chars() {
        let closes = match stack.last() {
            Some(&top) => (top == 'A' && c == 'B') || (top == 'C' && c == 'D'),
            None => false,
        };
        if closes {
            stack.pop();
        } else {
            stack.push(c);
        }
    }
    stack.len() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(seed: &mut i64) -> char {
    if next_random(seed) % 20 < 19 {
        ['A', 'B', 'C', 'D'][(next_random(seed) % 4) as usize]
    } else {
        'E'
    }
}

fn main() {
    let n = 1000000i64;
    let mut seed = 2696i64;
    let mut letters: Vec<char> = (0..n).map(|_| draw(&mut seed)).collect();
    let mut check = 0i64;
    for pass in 0..50 {
        for _ in 0..1000 {
            let k = (next_random(&mut seed) % n) as usize;
            letters[k] = draw(&mut seed);
        }
        let s: String = letters.iter().collect();
        check = (check * 1009 + min_length(&s) + pass) % 1000000007;
    }
    println!("50 passes over {} letters: checksum {}", n, check);
}
