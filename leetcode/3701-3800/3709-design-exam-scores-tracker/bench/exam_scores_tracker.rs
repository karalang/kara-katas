// Bench for LeetCode #3709: the star arm on
// 200 trackers generated in the loop, each
// taking 5000 records with a query after
// every record -- 1000000 records and
// 1000000 queries in all. The LCG seeded
// 3709 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536
// -- continues across trackers. Each record
// advances time by 1 + draw % 1000 (times
// strictly increasing, as guaranteed) and
// scores 1 + (draw % 1000) * 1000000 + draw %
// 1000000 from two draws, in 1..1000000000;
// each query is a random subrange of [1,
// latest time]. Generation is inside the
// timed region for every implementation. The
// sink folds each answer with fold(check,
// ans), where fold(check, v) = (check * 131 +
// v) % 1000000007 -- ans is at most 5000 *
// 1000000000, so the fold is exact in i64 --
// and prints "200 cases: checksum N".
//

struct ExamTracker {
    times: Vec<i64>,
    prefix: Vec<i64>,
}

impl ExamTracker {
    fn new() -> ExamTracker {
        ExamTracker {
            times: Vec::new(),
            prefix: vec![0],
        }
    }

    fn record(&mut self, time: i64,
            score: i64) {
        self.times.push(time);
        let last = *self.prefix.last().unwrap();
        self.prefix.push(last + score);
    }

    fn total_score(&self, start: i64,
            end: i64) -> i64 {
        if start > end {
            return 0;
        }
        let l = self.times
            .partition_point(|&t| t < start);
        let r = self.times
            .partition_point(|&t| t <= end);
        self.prefix[r] - self.prefix[l]
    }
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3709;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut tracker = ExamTracker::new();
        let mut time: i64 = 0;
        for _i in 0..5000 {
            time += 1
                + next_random(&mut state)
                    % 1000;
            let score = 1
                + (next_random(&mut state)
                    % 1000) * 1000000
                + next_random(&mut state)
                    % 1000000;
            tracker.record(time, score);
            let start = 1
                + next_random(&mut state)
                    % time;
            let end = start
                + next_random(&mut state)
                    % (time - start + 1);
            check = fold(check,
                tracker.total_score(start, end));
        }
    }
    println!("200 cases: checksum {}", check);
}
