// Bench for LeetCode #3635: the star
// arm on 50 queries, each at the
// constraint ceiling of n = m = 50000
// rides, generated in the loop from the
// LCG seeded 3635 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws the
// 50000 land starts, 50000 land
// durations, 50000 water starts and
// 50000 water durations in that order,
// each value 1 + draw % 100000, so
// starts and durations spread over
// the whole 1..100000 constraint
// range.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + got) % 1000000007 and prints
// "50 cases: checksum N".
//

package main

import "fmt"

func earliestAfter(firstStart []int64,
	firstDuration []int64,
	secondStart []int64,
	secondDuration []int64) int64 {
	firstEnd := firstStart[0] + firstDuration[0]
	for i := 1; i < len(firstStart); i++ {
		end := firstStart[i] + firstDuration[i]
		if end < firstEnd {
			firstEnd = end
		}
	}
	var best int64
	seen := false
	for j := 0; j < len(secondStart); j++ {
		start := secondStart[j]
		if firstEnd > start {
			start = firstEnd
		}
		cand := start + secondDuration[j]
		if !seen || cand < best {
			best = cand
			seen = true
		}
	}
	return best
}

func earliestFinishTime(landStart []int64,
	landDuration []int64,
	waterStart []int64,
	waterDuration []int64) int64 {
	if len(landStart) == 0 ||
		len(waterStart) == 0 {
		return 0
	}
	landFirst := earliestAfter(landStart,
		landDuration, waterStart, waterDuration)
	waterFirst := earliestAfter(waterStart,
		waterDuration, landStart, landDuration)
	if landFirst < waterFirst {
		return landFirst
	}
	return waterFirst
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3635
	var check int64
	for q := 0; q < 50; q++ {
		landStart := make([]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			landStart = append(landStart,
				1+nextRandom(&state)%100000)
		}
		landDuration := make([]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			landDuration = append(landDuration,
				1+nextRandom(&state)%100000)
		}
		waterStart := make([]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			waterStart = append(waterStart,
				1+nextRandom(&state)%100000)
		}
		waterDuration := make([]int64, 0, 50000)
		for i := 0; i < 50000; i++ {
			waterDuration = append(waterDuration,
				1+nextRandom(&state)%100000)
		}
		check = (check*131 +
			earliestFinishTime(landStart,
				landDuration, waterStart,
				waterDuration)) % 1000000007
	}
	fmt.Printf("50 cases: checksum %d\n", check)
}
