// Bench for LeetCode #3633: the star
// arm on 10000 queries, each at the
// constraint ceiling of n = m = 100
// rides, generated in the loop from the
// LCG seeded 3633 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws the
// 100 land starts, 100 land durations,
// 100 water starts and 100 water
// durations in that order, each value 1
// + draw % 1000, so starts and
// durations spread over the whole
// 1..1000 constraint range. Generation
// is inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got)
// % 1000000007 and prints "10000 cases:
// checksum N".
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
	var state int64 = 3633
	var check int64
	for q := 0; q < 10000; q++ {
		landStart := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			landStart = append(landStart,
				1+nextRandom(&state)%1000)
		}
		landDuration := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			landDuration = append(landDuration,
				1+nextRandom(&state)%1000)
		}
		waterStart := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			waterStart = append(waterStart,
				1+nextRandom(&state)%1000)
		}
		waterDuration := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			waterDuration = append(waterDuration,
				1+nextRandom(&state)%1000)
		}
		check = (check*131 +
			earliestFinishTime(landStart,
				landDuration, waterStart,
				waterDuration)) % 1000000007
	}
	fmt.Printf("10000 cases: checksum %d\n", check)
}
