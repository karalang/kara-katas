// LeetCode #2323 bench -- Rust: the star arm (sort both arrays,
// pair in order, largest ceil(job / worker) out of the zip
// iterator) on 20000 random cases from the LCG: 20..49 jobs of
// 1..1000 and as many workers of 1..100, drawn jobs first.

fn minimum_time(jobs: &mut [i64], workers: &mut [i64]) -> i64 {
    jobs.sort_unstable();
    workers.sort_unstable();
    jobs.iter()
        .zip(workers.iter())
        .map(|(job, worker)| (job + worker - 1) / worker)
        .max()
        .unwrap_or(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2323;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let n = 20 + next_random(&mut seed) % 30;
        let mut jobs: Vec<i64> = Vec::new();
        let mut workers: Vec<i64> = Vec::new();
        for _ in 0..n {
            jobs.push(1 + next_random(&mut seed) % 1000);
        }
        for _ in 0..n {
            workers.push(1 + next_random(&mut seed) % 100);
        }
        let got = minimum_time(&mut jobs, &mut workers);
        check = (check * 131 + got) % 1000000007;
    }
    println!("20000 random cases: checksum {}", check);
}
