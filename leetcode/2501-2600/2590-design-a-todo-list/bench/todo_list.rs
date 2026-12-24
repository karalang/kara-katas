// LeetCode #2590 bench -- Rust: the star arm (tasks
// grouped by owner in a HashMap of Vecs, queries cloning
// and sorting the owner's unfinished tasks) on 20 random cases
// from the LCG: 1..16384 adds each over 50 users, due
// dates 1..100000, descriptions from a 64-name pool, tags
// P0..P3 by mask; then every third task completed by its
// owner and every seventh (not already completed)
// attempted by the wrong user, then get_all and one tag
// query for each of the 50 users, results folded into the
// checksum by pool index.

use std::collections::HashMap;

#[derive(Clone)]
struct Task {
    id: i64,
    due: i64,
    desc: String,
    tags: Vec<String>,
    done: bool,
}

struct TodoList {
    next_id: i64,
    users: HashMap<i64, Vec<Task>>,
}

impl TodoList {
    fn new() -> TodoList {
        TodoList { next_id: 1, users: HashMap::new() }
    }

    fn add_task(&mut self, user_id: i64, desc: String,
                due: i64, tags: Vec<String>) -> i64 {
        let id = self.next_id;
        self.next_id += 1;
        self.users.entry(user_id).or_default().push(Task {
            id, due, desc, tags, done: false,
        });
        id
    }

    fn get_all_tasks(&self, user_id: i64) -> Vec<String> {
        match self.users.get(&user_id) {
            Some(tasks) => {
                let mut open: Vec<Task> = tasks.iter()
                    .filter(|t| !t.done).cloned().collect();
                open.sort_by(|a, b| a.due.cmp(&b.due)
                    .then(a.id.cmp(&b.id)));
                open.iter().map(|t| t.desc.clone()).collect()
            }
            None => Vec::new(),
        }
    }

    fn get_tasks_for_tag(&self, user_id: i64,
                         tag: &str) -> Vec<String> {
        match self.users.get(&user_id) {
            Some(tasks) => {
                let mut open: Vec<Task> = tasks.iter()
                    .filter(|t| !t.done
                        && t.tags.iter().any(|x| x == tag))
                    .cloned().collect();
                open.sort_by(|a, b| a.due.cmp(&b.due)
                    .then(a.id.cmp(&b.id)));
                open.iter().map(|t| t.desc.clone()).collect()
            }
            None => Vec::new(),
        }
    }

    fn complete_task(&mut self, user_id: i64, task_id: i64) {
        if let Some(tasks) = self.users.get_mut(&user_id) {
            for task in tasks.iter_mut() {
                if task.id == task_id {
                    task.done = true;
                }
            }
        }
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, value: i64) -> i64 {
    (check * 131 + value + 1) % 1000000007
}

fn tags_of(mask: i64) -> Vec<String> {
    let mut tags = Vec::new();
    let mut rest = mask;
    for t in 0..4 {
        if rest % 2 == 1 {
            tags.push(format!("P{}", t));
        }
        rest /= 2;
    }
    tags
}

fn code_of(pool: &[String], desc: &str) -> i64 {
    for (i, name) in pool.iter().enumerate() {
        if name == desc {
            return i as i64;
        }
    }
    -1
}

fn main() {
    let pool: Vec<String> =
        (0..64).map(|i| format!("D{}", i)).collect();
    let mut seed: i64 = 2590;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let n = 1 + next_random(&mut seed) % 16384;
        let mut todo = TodoList::new();
        let mut owners: Vec<i64> = Vec::new();
        for _ in 0..n {
            let user = 1 + next_random(&mut seed) % 50;
            let due = 1 + next_random(&mut seed) % 100000;
            let code = next_random(&mut seed) % 64;
            let mask = next_random(&mut seed) % 16;
            let id = todo.add_task(
                user, pool[code as usize].clone(), due,
                tags_of(mask));
            check = fold(check, id);
            owners.push(user);
        }
        for id in 1..n + 1 {
            if id % 3 == 0 {
                todo.complete_task(owners[(id - 1) as usize], id);
            } else if id % 7 == 0 {
                todo.complete_task(
                    owners[(id - 1) as usize] % 50 + 1, id);
            }
        }
        for user in 1..51 {
            let got = todo.get_all_tasks(user);
            check = fold(check, got.len() as i64);
            for desc in &got {
                check = fold(check, code_of(&pool, desc));
            }
            let tagged = todo.get_tasks_for_tag(
                user, &format!("P{}", user % 4));
            check = fold(check, tagged.len() as i64);
            for desc in &tagged {
                check = fold(check, code_of(&pool, desc));
            }
        }
    }
    println!("20 random cases: checksum {}", check);
}
