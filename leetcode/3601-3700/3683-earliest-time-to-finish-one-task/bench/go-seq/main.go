// Bench for LeetCode #3683: the star arm on
// 20000 cases generated in the loop. Each case
// is 100 tasks -- the length ceiling -- with
// start and duration each in 1..100, the full
// value range, drawn two per task from the LCG
// seeded 3683, state = (state * 1103515245 +
// 12345) % 2147483648, value = 1 + (state /
// 65536) % 100. Each case runs the full star
// arm: map every task to its finish s + t and
// take the minimum. Generation is inside the
// timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "20000
// cases: checksum N".
//


package main

import "fmt"

func earliestTime(tasks [][]int64) int64 {
	best := tasks[0][0] + tasks[0][1]
	for _, t := range tasks[1:] {
		if finish := t[0] + t[1]; finish < best {
			best = finish
		}
	}
	return best
}

func main() {
	state := int64(3683)
	var check int64
	for c := 0; c < 20000; c++ {
		tasks := make([][]int64, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 + 12345) % 2147483648
			s := 1 + (state/65536)%100
			state = (state*1103515245 + 12345) % 2147483648
			t := 1 + (state/65536)%100
			tasks = append(tasks, []int64{s, t})
		}
		ans := earliestTime(tasks)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
