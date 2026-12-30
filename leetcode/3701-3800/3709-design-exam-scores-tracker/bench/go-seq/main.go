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

package main

import (
	"fmt"
	"sort"
)

type ExamTracker struct {
	times  []int64
	prefix []int64
}

func newExamTracker() *ExamTracker {
	return &ExamTracker{prefix: []int64{0}}
}

func (tr *ExamTracker) record(time, score int64) {
	tr.times = append(tr.times, time)
	last := tr.prefix[len(tr.prefix)-1]
	tr.prefix = append(tr.prefix, last+score)
}

func (tr *ExamTracker) totalScore(start, end int64) int64 {
	if start > end {
		return 0
	}
	l := sort.Search(len(tr.times), func(i int) bool {
		return tr.times[i] >= start
	})
	r := sort.Search(len(tr.times), func(i int) bool {
		return tr.times[i] > end
	})
	return tr.prefix[r] - tr.prefix[l]
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3709)
	var check int64
	for c := 0; c < 200; c++ {
		tracker := newExamTracker()
		var time int64
		for i := 0; i < 5000; i++ {
			time += 1 + nextRandom(&state)%1000
			score := 1 + (nextRandom(&state)%1000)*1000000 +
				nextRandom(&state)%1000000
			tracker.record(time, score)
			start := 1 + nextRandom(&state)%time
			end := start + nextRandom(&state)%(time-start+1)
			check = fold(check,
				tracker.totalScore(start, end))
		}
	}
	fmt.Printf("200 cases: checksum %d\n", check)
}
