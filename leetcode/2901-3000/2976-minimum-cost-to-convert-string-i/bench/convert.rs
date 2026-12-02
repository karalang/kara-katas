// LeetCode #2976: Minimum Cost to Convert String I -- the bench twin of
// convert.kara: Floyd-Warshall on the 26 letters, then the cheapest
// change summed over the places where the words differ.

fn minimum_cost(source: &String, target: &String, original: &Vec<char>, changed: &Vec<char>, cost: &Vec<i64>) -> i64 {
    let far = i64::MAX / 4;
    let mut dist: Vec<Vec<i64>> = vec![vec![far; 26]; 26];
    for x in 0..26 {
        dist[x][x] = 0;
    }
    for i in 0..cost.len() {
        let from = original[i] as usize - 'a' as usize;
        let to = changed[i] as usize - 'a' as usize;
        dist[from][to] = dist[from][to].min(cost[i]);
    }
    for k in 0..26 {
        for x in 0..26 {
            for y in 0..26 {
                if dist[x][k] + dist[k][y] < dist[x][y] {
                    dist[x][y] = dist[x][k] + dist[k][y];
                }
            }
        }
    }
    let s = source.as_bytes();
    let t = target.as_bytes();
    let mut total = 0;
    for p in 0..s.len() {
        let step = dist[(s[p] - b'a') as usize][(t[p] - b'a') as usize];
        if step == far {
            return -1;
        }
        total += step;
    }
    total
}

static mut SEED: i64 = 2976;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn letter(k: i64) -> char {
    (b'a' + k as u8) as char
}

fn case(len: i64, alphabet: i64, rules: i64, top: i64) -> (String, String, Vec<char>, Vec<char>, Vec<i64>) {
    let source: String = (0..len).map(|_| letter(next_random() % alphabet)).collect();
    let target: String = (0..len).map(|_| letter(next_random() % alphabet)).collect();
    let mut original: Vec<char> = Vec::new();
    let mut changed: Vec<char> = Vec::new();
    let mut cost: Vec<i64> = Vec::new();
    for _ in 0..rules {
        let from = next_random() % alphabet;
        let to = (from + 1 + next_random() % (alphabet - 1)) % alphabet;
        original.push(letter(from));
        changed.push(letter(to));
        let wide = next_random() * 32768;
        cost.push(1 + (wide + next_random()) % top);
    }
    (source, target, original, changed, cost)
}

fn main() {
    let (count, rounds) = (100, 3i64);
    let cases: Vec<_> = (0..count).map(|_| case(100000, 26, 2000, 1000000)).collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for (source, target, original, changed, cost) in &cases {
            check = (check * 31 + minimum_cost(source, target, original, changed, cost) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} cases of 100000 letters and 2000 rules, {} rounds: checksum {}", count, rounds, check);
}
