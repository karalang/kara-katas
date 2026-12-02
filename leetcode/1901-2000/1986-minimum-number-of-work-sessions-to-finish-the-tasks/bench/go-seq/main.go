// LeetCode #1986 bench: ten sets of 14 tasks from 1 to 10, each with a
// session from the longest task to 15, drawn once; then 200 calls of
// the ★ arm, each on the set the checksum so far picks.

package main

import (
	"fmt"
	"math"
)

func minSessions(tasks []int64, sessionTime int64) int64 {
	// over every set of tasks done, as a bit mask, the fewest sessions and
	// then the least time used in the last of them, which is all the next
	// task needs to know: it joins the last session if it fits, and opens
	// a new one if not
	n := len(tasks)
	full := 1 << n
	sessions := make([]int64, full)
	used := make([]int64, full)
	for m := range sessions {
		sessions[m] = math.MaxInt64
	}
	sessions[0] = 1
	for mask := 0; mask < full; mask++ {
		if sessions[mask] == math.MaxInt64 {
			continue
		}
		for i := 0; i < n; i++ {
			if (mask>>i)&1 == 1 {
				continue
			}
			next := mask | (1 << i)
			var s, u int64
			if used[mask]+tasks[i] <= sessionTime {
				s, u = sessions[mask], used[mask]+tasks[i]
			} else {
				s, u = sessions[mask]+1, tasks[i]
			}
			if s < sessions[next] || (s == sessions[next] && u < used[next]) {
				sessions[next] = s
				used[next] = u
			}
		}
	}
	return sessions[full-1]
}

var seed int64 = 1986

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	sets := [][]int64{}
	times := []int64{}
	for s := 0; s < 10; s++ {
		tasks := make([]int64, 14)
		longest := int64(0)
		for i := range tasks {
			tasks[i] = 1 + nextRandom()%10
			longest = max(longest, tasks[i])
		}
		times = append(times, longest+nextRandom()%(16-longest))
		sets = append(sets, tasks)
	}
	var check int64
	for c := 0; c < 200; c++ {
		k := check % 10
		check = (check*31 + minSessions(sets[k], times[k])) % 1000000007
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
