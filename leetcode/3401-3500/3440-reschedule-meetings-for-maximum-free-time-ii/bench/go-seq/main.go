// LeetCode #3440 bench -- Go: the star arm (gaps
// plus the three largest gaps) on 200 random
// schedules from the LCG: 8000..12000 meetings, a
// gap of 0..9 before each, durations 1..10, and a
// trailing gap of 0..9. The checksum folds in each
// case's answer. Generation is inside the timed
// region.
package main

import (
	"fmt"
	"sort"
)

func rescheduleMeetings(eventTime int64, startTime []int64, endTime []int64) int64 {
	n := int64(len(startTime))
	if n == 0 {
		return eventTime
	}
	gaps := make([]int64, 0, n+1)
	gaps = append(gaps, startTime[0])
	for i := int64(1); i < n; i++ {
		gaps = append(gaps, startTime[i]-endTime[i-1])
	}
	gaps = append(gaps, eventTime-endTime[n-1])
	type pair struct{ size, index int64 }
	top := make([]pair, 0, 4)
	for i, g := range gaps {
		top = append(top, pair{g, int64(i)})
		sort.Slice(top, func(a, b int) bool {
			if top[a].size != top[b].size {
				return top[a].size < top[b].size
			}
			return top[a].index < top[b].index
		})
		if len(top) > 3 {
			top = top[1:]
		}
	}
	best := top[len(top)-1].size
	for i := int64(0); i < n; i++ {
		duration := endTime[i] - startTime[i]
		merged := gaps[i] + duration + gaps[i+1]
		fitsElsewhere := false
		for _, p := range top {
			if p.index != i && p.index != i+1 && p.size >= duration {
				fitsElsewhere = true
			}
		}
		candidate := merged - duration
		if fitsElsewhere {
			candidate = merged
		}
		if candidate > best {
			best = candidate
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3440
	var check int64
	for c := 0; c < 200; c++ {
		n := 8000 + nextRandom(&seed)%4001
		starts := make([]int64, 0, n)
		ends := make([]int64, 0, n)
		var at int64
		for i := int64(0); i < n; i++ {
			start := at + nextRandom(&seed)%10
			end := start + 1 + nextRandom(&seed)%10
			starts = append(starts, start)
			ends = append(ends, end)
			at = end
		}
		event := at + nextRandom(&seed)%10
		check = (check*131 + rescheduleMeetings(event, starts, ends)) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
