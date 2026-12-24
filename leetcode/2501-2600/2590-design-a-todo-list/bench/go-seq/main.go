// LeetCode #2590 bench -- Go: the star arm (tasks
// grouped by owner in a map of slices, queries sorting
// the owner's unfinished tasks) on 20 random cases
// from the LCG: 1..16384 adds each over 50 users, due
// dates 1..100000, descriptions from a 64-name pool, tags
// P0..P3 by mask; then every third task completed by its
// owner and every seventh (not already completed)
// attempted by the wrong user, then get_all and one tag
// query for each of the 50 users, results folded into the
// checksum by pool index.
package main

import (
	"fmt"
	"sort"
)

type task struct {
	id   int64
	due  int64
	desc string
	tags []string
	done bool
}

type todoList struct {
	nextID int64
	users  map[int64][]*task
}

func newTodoList() *todoList {
	return &todoList{nextID: 1, users: make(map[int64][]*task)}
}

func (t *todoList) addTask(userID int64, desc string,
	due int64, tags []string) int64 {
	id := t.nextID
	t.nextID++
	t.users[userID] = append(t.users[userID], &task{
		id: id, due: due, desc: desc, tags: tags,
	})
	return id
}

func (t *todoList) query(userID int64, tag string,
	byTag bool) []string {
	var open []*task
	for _, task := range t.users[userID] {
		if task.done {
			continue
		}
		if byTag {
			has := false
			for _, x := range task.tags {
				if x == tag {
					has = true
				}
			}
			if !has {
				continue
			}
		}
		open = append(open, task)
	}
	sort.Slice(open, func(i, j int) bool {
		if open[i].due != open[j].due {
			return open[i].due < open[j].due
		}
		return open[i].id < open[j].id
	})
	out := make([]string, len(open))
	for i, task := range open {
		out[i] = task.desc
	}
	return out
}

func (t *todoList) getAllTasks(userID int64) []string {
	return t.query(userID, "", false)
}

func (t *todoList) getTasksForTag(userID int64,
	tag string) []string {
	return t.query(userID, tag, true)
}

func (t *todoList) completeTask(userID, taskID int64) {
	for _, task := range t.users[userID] {
		if task.id == taskID {
			task.done = true
		}
	}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fold(check, value int64) int64 {
	return (check*131 + value + 1) % 1000000007
}

func tagsOf(mask int64) []string {
	var tags []string
	rest := mask
	for t := int64(0); t < 4; t++ {
		if rest%2 == 1 {
			tags = append(tags, fmt.Sprintf("P%d", t))
		}
		rest /= 2
	}
	return tags
}

func codeOf(pool []string, desc string) int64 {
	for i, name := range pool {
		if name == desc {
			return int64(i)
		}
	}
	return -1
}

func main() {
	pool := make([]string, 64)
	for i := range pool {
		pool[i] = fmt.Sprintf("D%d", i)
	}
	var seed int64 = 2590
	var check int64
	for c := 0; c < 20; c++ {
		n := 1 + nextRandom(&seed)%16384
		todo := newTodoList()
		owners := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			user := 1 + nextRandom(&seed)%50
			due := 1 + nextRandom(&seed)%100000
			code := nextRandom(&seed) % 64
			mask := nextRandom(&seed) % 16
			id := todo.addTask(user, pool[code], due,
				tagsOf(mask))
			check = fold(check, id)
			owners = append(owners, user)
		}
		for id := int64(1); id <= n; id++ {
			if id%3 == 0 {
				todo.completeTask(owners[id-1], id)
			} else if id%7 == 0 {
				todo.completeTask(owners[id-1]%50+1, id)
			}
		}
		for user := int64(1); user <= 50; user++ {
			got := todo.getAllTasks(user)
			check = fold(check, int64(len(got)))
			for _, desc := range got {
				check = fold(check, codeOf(pool, desc))
			}
			tagged := todo.getTasksForTag(user,
				fmt.Sprintf("P%d", user%4))
			check = fold(check, int64(len(tagged)))
			for _, desc := range tagged {
				check = fold(check, codeOf(pool, desc))
			}
		}
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
