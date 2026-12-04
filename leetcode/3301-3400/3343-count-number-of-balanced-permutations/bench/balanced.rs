// LeetCode #3343 -- the bench in Rust, the ★ arm: the digits counted,
// then a table over them from 0 to 9 of the ways to fill `e` even
// positions with digits summing to `s`, each digit's copies split
// between the even and odd positions still free by two binomials from
// Pascal's triangle.

const MOD: i64 = 1000000007;

fn count_balanced_permutations(num: &str) -> i64 {
    let n = num.len() as i64;
    let mut count = vec![0i64; 10];
    let mut total = 0i64;
    for b in num.bytes() {
        let d = (b - b'0') as i64;
        count[d as usize] += 1;
        total += d;
    }
    if total % 2 == 1 {
        return 0;
    }
    let half = total / 2;
    let evens = (n + 1) / 2;
    let odds = n / 2;
    let mut choose = vec![vec![0i64; (n + 1) as usize]; (n + 1) as usize];
    for i in 0..(n + 1) as usize {
        choose[i][0] = 1;
        for j in 1..i + 1 {
            choose[i][j] = (choose[i - 1][j - 1] + choose[i - 1][j]) % MOD;
        }
    }
    let mut ways = vec![vec![0i64; (half + 1) as usize]; (evens + 1) as usize];
    ways[0][0] = 1;
    let mut placed = 0i64;
    for d in 0..10i64 {
        let c = count[d as usize];
        let mut next = vec![vec![0i64; (half + 1) as usize]; (evens + 1) as usize];
        for e in 0..evens + 1 {
            let o = placed - e;
            if o < 0 || o > odds {
                continue;
            }
            for s in 0..half + 1 {
                if ways[e as usize][s as usize] == 0 {
                    continue;
                }
                for k in 0..c + 1 {
                    let (ne, no, ns) = (e + k, o + c - k, s + d * k);
                    if ne > evens || no > odds || ns > half {
                        continue;
                    }
                    let spread = choose[(evens - e) as usize][k as usize] * choose[(odds - o) as usize][(c - k) as usize] % MOD;
                    next[ne as usize][ns as usize] = (next[ne as usize][ns as usize] + ways[e as usize][s as usize] * spread) % MOD;
                }
            }
        }
        ways = next;
        placed += c;
    }
    ways[evens as usize][half as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 320 strings of 80 digits, the constraints' most, all drawn before
    // any is answered: 79 random digits and a last one that makes the
    // sum even
    let mut seed: i64 = 3343;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..320 {
        let mut num = String::new();
        let mut sum = 0;
        for _ in 0..79 {
            let d = next_random(&mut seed) % 10;
            sum += d;
            num.push(char::from_digit(d as u32, 10).unwrap());
        }
        let last = 2 * (next_random(&mut seed) % 5) + sum % 2;
        num.push(char::from_digit(last as u32, 10).unwrap());
        strings.push(num);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for num in &strings {
        let ways = count_balanced_permutations(num);
        total += ways;
        check = (check * 31 + ways) % 1000000007;
    }
    println!("{} strings of 80 digits: sum {}, checksum {}", strings.len(), total, check);
}
